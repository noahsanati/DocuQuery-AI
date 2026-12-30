"""Generate original fictional business PDFs for demos and the benchmark."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from docuquery.config import SAMPLE_DIR
from docuquery.pdf_build import write_text_pdf

DOCUMENTS = {
    "northwind_q3_2026_financial_summary.pdf": {
        "title": "Northwind Analytics Q3 2026 Financial Summary",
        "pages": [
            """Northwind Analytics, Inc.
Q3 2026 Financial Summary
Headquarters: 480 Market Street, Suite 1200, Seattle, WA
Reporting period: July 1, 2026 through September 30, 2026

Leadership
Chief Executive Officer: Priya Raman
Chief Financial Officer: Daniel Okonkwo
Chief Operating Officer: Luis Herrera

Company overview
Northwind Analytics sells planning software and advisory services to mid-market retailers and logistics firms. The company employed 214 people at the end of Q3 2026.

Revenue highlights
Q3 2026 revenue was $18.4 million.
Q3 2025 revenue was $15.1 million.
Year-over-year revenue growth was 21.9 percent.
Insight Cloud produced 62 percent of Q3 2026 revenue.
Advisory Services produced 38 percent of Q3 2026 revenue.""",
            """Operating results
Q3 2026 operating expenses were $12.7 million.
Q3 2026 net income was $3.2 million.
Cash and cash equivalents on September 30, 2026 were $27.6 million.

Customers
The largest customer in Q3 2026 was Harbor Freight Cooperative, which accounted for 11 percent of quarterly revenue.
No other customer accounted for more than 7 percent of quarterly revenue.

Dividend
The board approved a cash dividend of $0.18 per share.
The dividend is payable on November 14, 2026 to shareholders of record on October 31, 2026.""",
            """Outlook
Management issued Q4 2026 revenue guidance of $19.0 million to $19.6 million.
The company expects Insight Cloud renewals to remain the main growth driver.

Audit
The independent auditor is Lang and Birch LLP.
This summary is an internal fictional briefing prepared for DocuQuery AI demonstrations.
It is not an official filing and does not describe a real company.""",
        ],
    },
    "helios_warehouse_safety_handbook.pdf": {
        "title": "Helios Logistics Warehouse Safety Handbook",
        "pages": [
            """Helios Logistics
Warehouse Safety Handbook
Effective date: March 1, 2026
Facility: Building C, 90 Dockside Road, Newark, NJ
Safety officer: Marisol Vega

Purpose
This handbook sets daily safety rules for warehouse associates, contractors, and visitors at the Newark facility.

Required equipment
All floor staff must wear steel-toe boots and a high-visibility vest.
Gloves are required in cold storage.
Cold storage is maintained between -18 C and -22 C.""",
            """Equipment and stacking
Forklift certification must be renewed every 24 months.
The maximum pallet stack height is 1.8 meters.
Damaged pallets must be removed from service before the end of the shift.

Incident reporting
Any injury, spill, or near miss must be reported to the shift supervisor within 30 minutes.
The lost-time injury target for 2026 is zero.

First aid
First aid kits are located at Aisles 3, 9, and 14.""",
            """Visitors and overtime
Visitors must sign in at reception and wear a yellow badge while on the warehouse floor.
Overtime requires written approval from the operations manager before 4:00 p.m.

Emergency assembly
The emergency assembly point is the north parking lot at Gate 4.
This handbook is a fictional demonstration document for DocuQuery AI.""",
        ],
    },
    "meridian_clinic_billing_policy.pdf": {
        "title": "Meridian Community Clinic Billing and Insurance Policy",
        "pages": [
            """Meridian Community Clinic
Billing and Insurance Policy
Clinic address: 215 Willow Avenue, Portland, OR
Billing director: Hannah Cho
Policy date: January 15, 2026

Payment terms
Patient balances are due 30 days from the statement date.
Uninsured patients receive a 20 percent discount if the balance is paid within 14 days.
Copays are collected at check-in.

Accepted insurance
The clinic accepts Cascade Health, Pacific Blue, SummitCare, and Medicare.
Out-of-state Medicaid is not accepted except for emergency treatment.""",
            """Appointments and bills
The missed appointment fee is $35.
The fee is waived when the patient gives at least 24 hours of notice.
Patients may request an itemized bill, which is provided within 10 business days.

Financial assistance
Financial assistance is available when household income is below 250 percent of the federal poverty level.
Records requests cost $0.25 per page after the first 25 pages.""",
            """Contact
The after-hours nurse line is (503) 555-0148.
Billing questions can be directed to Hannah Cho through the clinic front desk.
This policy is a fictional demonstration document for DocuQuery AI.""",
        ],
    },
    "atlas_ar7_inspection_drone_spec.pdf": {
        "title": "Atlas Robotics AR-7 Inspection Drone Specification",
        "pages": [
            """Atlas Robotics
AR-7 Inspection Drone Specification
Manufacturer location: Austin, TX
Document date: May 4, 2026

Airframe and flight
Flight time: 42 minutes
Maximum range: 8.5 km
Weight: 2.4 kg
Ingress protection: IP54
Maximum wind resistance: 12 m/s
Obstacle avoidance: 6-direction

Environment
Operating temperature: -10 C to 45 C""",
            """Imaging and power
Camera: 48 MP stills and 4K/60 video
Onboard storage: microSD up to 512 GB
Battery: 6S 12,000 mAh
Charge time: 95 minutes

Commercial terms
List price: $4,850
Warranty: 24 months
Compatible software: Atlas FieldView 3.2 or later
This specification is a fictional demonstration document for DocuQuery AI.""",
        ],
    },
    "cedar_pine_store_operations_manual.pdf": {
        "title": "Cedar and Pine Store Operations Manual",
        "pages": [
            """Cedar and Pine Home Goods
Store Operations Manual
Flagship store: 18 King Street, Burlington, VT
Store manager: Elena Vasquez
Manual date: February 2, 2026

Hours
Monday to Saturday: 9:00 a.m. to 7:00 p.m.
Sunday: 10:00 a.m. to 5:00 p.m.
The store is closed on Thanksgiving Day and Christmas Day.

Returns
Standard returns are accepted within 45 days with a receipt.
Gift receipts allow exchange only for 60 days.""",
            """Staff and cash handling
Employees receive a 30 percent discount after 90 days of employment.
A cash drop is required when a drawer exceeds $400.
Inventory is counted on the last Sunday of each month.

Loyalty program
The loyalty program is called Pine Circle.
Members earn 1 point per $1 spent.
Redemption rate: 100 points equals $5.
This manual is a fictional demonstration document for DocuQuery AI.""",
        ],
    },
}


def main() -> None:
    SAMPLE_DIR.mkdir(parents=True, exist_ok=True)
    for filename, spec in DOCUMENTS.items():
        path = write_text_pdf(SAMPLE_DIR / filename, spec["pages"], title=spec["title"])
        print(f"Wrote {path}")


if __name__ == "__main__":
    main()
