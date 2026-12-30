"""Run the manually verifiable DocuQuery AI benchmark against local Ollama."""

from __future__ import annotations

import json
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from docuquery.config import BENCHMARK_DIR, SAMPLE_DIR
from docuquery.generator import check_model_available
from docuquery.pipeline import answer_question
from docuquery.store import DocumentStore


def normalize(text: str) -> str:
    return " ".join(text.lower().replace(",", "").split())


def fact_present(answer: str, fact: str) -> bool:
    haystack = normalize(answer)
    needle = normalize(fact)
    if needle in haystack:
        return True
    # Allow $4850 vs $4,850 after comma stripping.
    return needle.replace("$", "") in haystack.replace("$", "")


def load_samples(store: DocumentStore) -> None:
    pdfs = sorted(SAMPLE_DIR.glob("*.pdf"))
    if not pdfs:
        raise SystemExit("No sample PDFs found. Run: python scripts/generate_samples.py")
    for path in pdfs:
        store.add_pdf(path.read_bytes(), path.name)


def score_item(item: dict, result) -> dict:
    sources = result.sources or []
    retrieved_pages = [source["page_number"] for source in sources]
    retrieved_files = [source["filename"] for source in sources]
    page_hit = False
    if item["answerable"] and item.get("expected_filename"):
        page_hit = any(
            source["filename"] == item["expected_filename"] and source["page_number"] in item["expected_pages"]
            for source in sources
        )

    facts_found = [fact for fact in item.get("expected_facts", []) if fact_present(result.answer, fact)]
    if item["answerable"]:
        answer_correct = (not result.abstained) and len(facts_found) == len(item.get("expected_facts", []))
    else:
        answer_correct = bool(result.abstained)

    return {
        "id": item["id"],
        "question": item["question"],
        "answerable": item["answerable"],
        "abstained": result.abstained,
        "reason": result.reason,
        "answer": result.answer,
        "retrieval_score": result.retrieval_score,
        "retrieved_files": retrieved_files,
        "retrieved_pages": retrieved_pages,
        "page_hit": page_hit,
        "facts_found": facts_found,
        "correct": answer_correct,
        "sources": sources,
    }


def write_reports(rows: list[dict], model_info: dict) -> None:
    BENCHMARK_DIR.mkdir(parents=True, exist_ok=True)
    results_path = BENCHMARK_DIR / "results.json"
    report_path = BENCHMARK_DIR / "RESULTS.md"

    answerable = [row for row in rows if row["answerable"]]
    unanswerable = [row for row in rows if not row["answerable"]]
    summary = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "model": model_info,
        "total_questions": len(rows),
        "answerable_questions": len(answerable),
        "unanswerable_questions": len(unanswerable),
        "answerable_correct": sum(1 for row in answerable if row["correct"]),
        "unanswerable_correct": sum(1 for row in unanswerable if row["correct"]),
        "overall_correct": sum(1 for row in rows if row["correct"]),
        "page_hits": sum(1 for row in answerable if row["page_hit"]),
        "rows": rows,
    }
    results_path.write_text(json.dumps(summary, indent=2), encoding="utf-8")

    lines = [
        "# DocuQuery AI Benchmark Results",
        "",
        f"- Generated at: {summary['generated_at']}",
        f"- Model host: {model_info.get('host')}",
        f"- Model: {model_info.get('model')}",
        f"- Total questions: {summary['total_questions']}",
        f"- Answerable correct: {summary['answerable_correct']} / {summary['answerable_questions']}",
        f"- Unanswerable correct (abstained): {summary['unanswerable_correct']} / {summary['unanswerable_questions']}",
        f"- Overall correct: {summary['overall_correct']} / {summary['total_questions']}",
        f"- Answerable questions with expected page retrieved: {summary['page_hits']} / {summary['answerable_questions']}",
        "",
        "A question is marked correct when an answerable item includes every expected fact and is not an abstention, or when an unanswerable item abstains.",
        "These figures are produced by `python benchmark/run_benchmark.py` and are not estimated.",
        "",
        "| ID | Answerable | Correct | Abstained | Page hit | Question |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    for row in rows:
        lines.append(
            f"| {row['id']} | {row['answerable']} | {row['correct']} | {row['abstained']} | "
            f"{row['page_hit'] if row['answerable'] else 'n/a'} | {row['question']} |"
        )

    lines.extend(["", "## Per-question answers", ""])
    for row in rows:
        lines.append(f"### {row['id']}")
        lines.append(f"- Question: {row['question']}")
        lines.append(f"- Correct: {row['correct']}")
        lines.append(f"- Abstained: {row['abstained']}")
        lines.append(f"- Retrieval score: {row['retrieval_score']}")
        lines.append(f"- Answer: {row['answer']}")
        if row["sources"]:
            lines.append("- Sources:")
            for source in row["sources"]:
                excerpt = source["excerpt"].replace("\n", " ")
                lines.append(
                    f"  - {source['filename']} page {source['page_number']} "
                    f"(score {source['score']}): {excerpt}"
                )
        lines.append("")

    report_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote {results_path}")
    print(f"Wrote {report_path}")
    print(
        f"Overall: {summary['overall_correct']}/{summary['total_questions']} | "
        f"Answerable: {summary['answerable_correct']}/{summary['answerable_questions']} | "
        f"Unanswerable: {summary['unanswerable_correct']}/{summary['unanswerable_questions']}"
    )


def main() -> None:
    model_info = check_model_available()
    questions = json.loads((BENCHMARK_DIR / "questions.json").read_text(encoding="utf-8"))
    store = DocumentStore()
    load_samples(store)

    rows = []
    for item in questions:
        print(f"Running {item['id']}: {item['question']}")
        result = answer_question(item["question"], document_store=store)
        scored = score_item(item, result)
        rows.append(scored)
        print(f"  correct={scored['correct']} abstained={scored['abstained']}")

    write_reports(rows, model_info)


if __name__ == "__main__":
    main()
