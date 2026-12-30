# DocuQuery AI Benchmark Results

- Generated at: 2026-12-30T18:14:26.593856+00:00
- Model host: http://127.0.0.1:11434
- Model: llama3.2
- Total questions: 24
- Answerable correct: 18 / 18
- Unanswerable correct (abstained): 6 / 6
- Overall correct: 24 / 24
- Answerable questions with expected page retrieved: 18 / 18

A question is marked correct when an answerable item includes every expected fact and is not an abstention, or when an unanswerable item abstains.
These figures are produced by `python benchmark/run_benchmark.py` and are not estimated.

| ID | Answerable | Correct | Abstained | Page hit | Question |
| --- | --- | --- | --- | --- | --- |
| q01 | True | True | False | True | What was Northwind Analytics Q3 2026 revenue? |
| q02 | True | True | False | True | Who is the chief financial officer of Northwind Analytics? |
| q03 | True | True | False | True | What Q4 2026 revenue guidance did Northwind Analytics issue? |
| q04 | True | True | False | True | What cash dividend did the Northwind Analytics board approve? |
| q05 | True | True | False | True | How many people did Northwind Analytics employ at the end of Q3 2026? |
| q06 | True | True | False | True | Where is the Helios Logistics warehouse facility located? |
| q07 | True | True | False | True | How often must forklift certification be renewed at Helios Logistics? |
| q08 | True | True | False | True | What is the maximum pallet stack height at Helios Logistics? |
| q09 | True | True | False | True | Who is the safety officer at the Helios Logistics Newark facility? |
| q10 | True | True | False | True | What is the missed appointment fee at Meridian Community Clinic? |
| q11 | True | True | False | True | Which insurers does Meridian Community Clinic accept? |
| q12 | True | True | False | True | What is the after-hours nurse line for Meridian Community Clinic? |
| q13 | True | True | False | True | What is the flight time of the Atlas AR-7 inspection drone? |
| q14 | True | True | False | True | What is the list price of the AR-7 inspection drone? |
| q15 | True | True | False | True | Which software version is compatible with the AR-7 drone? |
| q16 | True | True | False | True | What are the Sunday opening hours of the Cedar and Pine flagship store? |
| q17 | True | True | False | True | What employee discount does Cedar and Pine offer, and when does it start? |
| q18 | True | True | False | True | How many Pine Circle points are needed to redeem $5? |
| q19 | False | True | True | n/a | What was Northwind Analytics Q1 2026 revenue? |
| q20 | False | True | True | n/a | Who is the chief executive officer of Atlas Robotics? |
| q21 | False | True | True | n/a | Does Meridian Community Clinic offer dental implants? |
| q22 | False | True | True | n/a | What was Helios Logistics annual revenue in 2025? |
| q23 | False | True | True | n/a | How many retail stores does Cedar and Pine operate nationwide? |
| q24 | False | True | True | n/a | What is the personal email address of Priya Raman? |

## Per-question answers

### q01
- Question: What was Northwind Analytics Q3 2026 revenue?
- Correct: True
- Abstained: False
- Retrieval score: 0.5063
- Answer: Q3 2026 revenue was $18.4 million.

This information is found in Excerpt 1, page 1, under the section "Revenue highlights".
- Sources:
  - northwind_q3_2026_financial_summary.pdf page 1 (score 0.5063): overview Northwind Analytics sells planning software and advisory services to mid-market retailers and logistics firms. The company employed 214 people at the end of Q3 2026. Revenue highlights Q3 2026 revenue was $18.4 million. Q3 2025 revenue was $15.1 million. Year-over-year revenue growth was 21.9 percent. Insight Cloud produced 62 percent of Q3 2026 revenue. Advisory Services produced 38 percent of Q3 2026 revenue.
  - northwind_q3_2026_financial_summary.pdf page 1 (score 0.2918): Northwind Analytics, Inc. Q3 2026 Financial Summary Headquarters: 480 Market Street, Suite 1200, Seattle, WA Reporting period: July 1, 2026 through September 30, 2026 Leadership Chief Executive Officer: Priya Raman Chief Financial Officer: Daniel Okonkwo Chief Operating Officer: Luis Herrera Company overview Northwind Analytics sells planning software and advisory services to mid-market retailers and logistics firms.
  - northwind_q3_2026_financial_summary.pdf page 2 (score 0.2113): Operating results Q3 2026 operating expenses were $12.7 million. Q3 2026 net income was $3.2 million. Cash and cash equivalents on September 30, 2026 were $27.6 million. Customers The largest customer in Q3 2026 was Harbor Freight Cooperative, which accounted for 11 percent of quarterly revenue. No other customer accounted for more than 7 percent of quarterly revenue. Dividend The board approved a cash dividend of $0.18 per share. The dividend is payable on November 14, 2026 to shareholders of record on October 31, 2026.
  - northwind_q3_2026_financial_summary.pdf page 3 (score 0.0728): Outlook Management issued Q4 2026 revenue guidance of $19.0 million to $19.6 million. The company expects Insight Cloud renewals to remain the main growth driver. Audit The independent auditor is Lang and Birch LLP. This summary is an internal fictional briefing prepared for DocuQuery AI demonstrations. It is not an official filing and does not describe a real company.

### q02
- Question: Who is the chief financial officer of Northwind Analytics?
- Correct: True
- Abstained: False
- Retrieval score: 0.4966
- Answer: The chief financial officer of Northwind Analytics is Daniel Okonkwo. (Page 1 of the file northwind_q3_2026_financial_summary.pdf)
- Sources:
  - northwind_q3_2026_financial_summary.pdf page 1 (score 0.4966): Northwind Analytics, Inc. Q3 2026 Financial Summary Headquarters: 480 Market Street, Suite 1200, Seattle, WA Reporting period: July 1, 2026 through September 30, 2026 Leadership Chief Executive Officer: Priya Raman Chief Financial Officer: Daniel Okonkwo Chief Operating Officer: Luis Herrera Company overview Northwind Analytics sells planning software and advisory services to mid-market retailers and logistics firms.
  - northwind_q3_2026_financial_summary.pdf page 1 (score 0.0715): overview Northwind Analytics sells planning software and advisory services to mid-market retailers and logistics firms. The company employed 214 people at the end of Q3 2026. Revenue highlights Q3 2026 revenue was $18.4 million. Q3 2025 revenue was $15.1 million. Year-over-year revenue growth was 21.9 percent. Insight Cloud produced 62 percent of Q3 2026 revenue. Advisory Services produced 38 percent of Q3 2026 revenue.
  - meridian_clinic_billing_policy.pdf page 2 (score 0.0634): Appointments and bills The missed appointment fee is $35. The fee is waived when the patient gives at least 24 hours of notice. Patients may request an itemized bill, which is provided within 10 business days. Financial assistance Financial assistance is available when household income is below 250 percent of the federal poverty level. Records requests cost $0.25 per page after the first 25 pages.
  - helios_warehouse_safety_handbook.pdf page 1 (score 0.0267): Helios Logistics Warehouse Safety Handbook Effective date: March 1, 2026 Facility: Building C, 90 Dockside Road, Newark, NJ Safety officer: Marisol Vega Purpose This handbook sets daily safety rules for warehouse associates, contractors, and visitors at the Newark facility. Required equipment All floor staff must wear steel-toe boots and a high-visibility vest. Gloves are required in cold storage. Cold storage is maintained between -18 C and -22 C.

### q03
- Question: What Q4 2026 revenue guidance did Northwind Analytics issue?
- Correct: True
- Abstained: False
- Retrieval score: 0.2859
- Answer: Management issued Q4 2026 revenue guidance of $19.0 million to $19.6 million.

This information can be found in Excerpt 2, page 3.
- Sources:
  - northwind_q3_2026_financial_summary.pdf page 1 (score 0.2859): overview Northwind Analytics sells planning software and advisory services to mid-market retailers and logistics firms. The company employed 214 people at the end of Q3 2026. Revenue highlights Q3 2026 revenue was $18.4 million. Q3 2025 revenue was $15.1 million. Year-over-year revenue growth was 21.9 percent. Insight Cloud produced 62 percent of Q3 2026 revenue. Advisory Services produced 38 percent of Q3 2026 revenue.
  - northwind_q3_2026_financial_summary.pdf page 3 (score 0.2272): Outlook Management issued Q4 2026 revenue guidance of $19.0 million to $19.6 million. The company expects Insight Cloud renewals to remain the main growth driver. Audit The independent auditor is Lang and Birch LLP. This summary is an internal fictional briefing prepared for DocuQuery AI demonstrations. It is not an official filing and does not describe a real company.
  - northwind_q3_2026_financial_summary.pdf page 1 (score 0.1794): Northwind Analytics, Inc. Q3 2026 Financial Summary Headquarters: 480 Market Street, Suite 1200, Seattle, WA Reporting period: July 1, 2026 through September 30, 2026 Leadership Chief Executive Officer: Priya Raman Chief Financial Officer: Daniel Okonkwo Chief Operating Officer: Luis Herrera Company overview Northwind Analytics sells planning software and advisory services to mid-market retailers and logistics firms.
  - northwind_q3_2026_financial_summary.pdf page 2 (score 0.0762): Operating results Q3 2026 operating expenses were $12.7 million. Q3 2026 net income was $3.2 million. Cash and cash equivalents on September 30, 2026 were $27.6 million. Customers The largest customer in Q3 2026 was Harbor Freight Cooperative, which accounted for 11 percent of quarterly revenue. No other customer accounted for more than 7 percent of quarterly revenue. Dividend The board approved a cash dividend of $0.18 per share. The dividend is payable on November 14, 2026 to shareholders of record on October 31, 2026.

### q04
- Question: What cash dividend did the Northwind Analytics board approve?
- Correct: True
- Abstained: False
- Retrieval score: 0.2531
- Answer: The Northwind Analytics board approved a cash dividend of $0.18 per share. (Page 2 of the file northwind_q3_2026_financial_summary.pdf)
- Sources:
  - northwind_q3_2026_financial_summary.pdf page 2 (score 0.2531): Operating results Q3 2026 operating expenses were $12.7 million. Q3 2026 net income was $3.2 million. Cash and cash equivalents on September 30, 2026 were $27.6 million. Customers The largest customer in Q3 2026 was Harbor Freight Cooperative, which accounted for 11 percent of quarterly revenue. No other customer accounted for more than 7 percent of quarterly revenue. Dividend The board approved a cash dividend of $0.18 per share. The dividend is payable on November 14, 2026 to shareholders of record on October 31, 2026.
  - northwind_q3_2026_financial_summary.pdf page 1 (score 0.1788): Northwind Analytics, Inc. Q3 2026 Financial Summary Headquarters: 480 Market Street, Suite 1200, Seattle, WA Reporting period: July 1, 2026 through September 30, 2026 Leadership Chief Executive Officer: Priya Raman Chief Financial Officer: Daniel Okonkwo Chief Operating Officer: Luis Herrera Company overview Northwind Analytics sells planning software and advisory services to mid-market retailers and logistics firms.
  - northwind_q3_2026_financial_summary.pdf page 1 (score 0.0758): overview Northwind Analytics sells planning software and advisory services to mid-market retailers and logistics firms. The company employed 214 people at the end of Q3 2026. Revenue highlights Q3 2026 revenue was $18.4 million. Q3 2025 revenue was $15.1 million. Year-over-year revenue growth was 21.9 percent. Insight Cloud produced 62 percent of Q3 2026 revenue. Advisory Services produced 38 percent of Q3 2026 revenue.
  - cedar_pine_store_operations_manual.pdf page 2 (score 0.0673): Staff and cash handling Employees receive a 30 percent discount after 90 days of employment. A cash drop is required when a drawer exceeds $400. Inventory is counted on the last Sunday of each month. Loyalty program The loyalty program is called Pine Circle. Members earn 1 point per $1 spent. Redemption rate: 100 points equals $5. This manual is a fictional demonstration document for DocuQuery AI.

### q05
- Question: How many people did Northwind Analytics employ at the end of Q3 2026?
- Correct: True
- Abstained: False
- Retrieval score: 0.3657
- Answer: Northwind Analytics employed 214 people at the end of Q3 2026. (Page 1 of the financial summary document)
- Sources:
  - northwind_q3_2026_financial_summary.pdf page 1 (score 0.3657): overview Northwind Analytics sells planning software and advisory services to mid-market retailers and logistics firms. The company employed 214 people at the end of Q3 2026. Revenue highlights Q3 2026 revenue was $18.4 million. Q3 2025 revenue was $15.1 million. Year-over-year revenue growth was 21.9 percent. Insight Cloud produced 62 percent of Q3 2026 revenue. Advisory Services produced 38 percent of Q3 2026 revenue.
  - northwind_q3_2026_financial_summary.pdf page 1 (score 0.2439): Northwind Analytics, Inc. Q3 2026 Financial Summary Headquarters: 480 Market Street, Suite 1200, Seattle, WA Reporting period: July 1, 2026 through September 30, 2026 Leadership Chief Executive Officer: Priya Raman Chief Financial Officer: Daniel Okonkwo Chief Operating Officer: Luis Herrera Company overview Northwind Analytics sells planning software and advisory services to mid-market retailers and logistics firms.
  - northwind_q3_2026_financial_summary.pdf page 2 (score 0.1643): Operating results Q3 2026 operating expenses were $12.7 million. Q3 2026 net income was $3.2 million. Cash and cash equivalents on September 30, 2026 were $27.6 million. Customers The largest customer in Q3 2026 was Harbor Freight Cooperative, which accounted for 11 percent of quarterly revenue. No other customer accounted for more than 7 percent of quarterly revenue. Dividend The board approved a cash dividend of $0.18 per share. The dividend is payable on November 14, 2026 to shareholders of record on October 31, 2026.
  - helios_warehouse_safety_handbook.pdf page 2 (score 0.0421): Equipment and stacking Forklift certification must be renewed every 24 months. The maximum pallet stack height is 1.8 meters. Damaged pallets must be removed from service before the end of the shift. Incident reporting Any injury, spill, or near miss must be reported to the shift supervisor within 30 minutes. The lost-time injury target for 2026 is zero. First aid First aid kits are located at Aisles 3, 9, and 14.

### q06
- Question: Where is the Helios Logistics warehouse facility located?
- Correct: True
- Abstained: False
- Retrieval score: 0.2603
- Answer: The Helios Logistics warehouse facility is located at Building C, 90 Dockside Road, Newark, NJ. (Page 1 of the helios_warehouse_safety_handbook.pdf)
- Sources:
  - helios_warehouse_safety_handbook.pdf page 1 (score 0.2603): Helios Logistics Warehouse Safety Handbook Effective date: March 1, 2026 Facility: Building C, 90 Dockside Road, Newark, NJ Safety officer: Marisol Vega Purpose This handbook sets daily safety rules for warehouse associates, contractors, and visitors at the Newark facility. Required equipment All floor staff must wear steel-toe boots and a high-visibility vest. Gloves are required in cold storage. Cold storage is maintained between -18 C and -22 C.
  - helios_warehouse_safety_handbook.pdf page 2 (score 0.0437): Equipment and stacking Forklift certification must be renewed every 24 months. The maximum pallet stack height is 1.8 meters. Damaged pallets must be removed from service before the end of the shift. Incident reporting Any injury, spill, or near miss must be reported to the shift supervisor within 30 minutes. The lost-time injury target for 2026 is zero. First aid First aid kits are located at Aisles 3, 9, and 14.
  - helios_warehouse_safety_handbook.pdf page 3 (score 0.0372): Visitors and overtime Visitors must sign in at reception and wear a yellow badge while on the warehouse floor. Overtime requires written approval from the operations manager before 4:00 p.m. Emergency assembly The emergency assembly point is the north parking lot at Gate 4. This handbook is a fictional demonstration document for DocuQuery AI.
  - northwind_q3_2026_financial_summary.pdf page 1 (score 0.0229): Northwind Analytics, Inc. Q3 2026 Financial Summary Headquarters: 480 Market Street, Suite 1200, Seattle, WA Reporting period: July 1, 2026 through September 30, 2026 Leadership Chief Executive Officer: Priya Raman Chief Financial Officer: Daniel Okonkwo Chief Operating Officer: Luis Herrera Company overview Northwind Analytics sells planning software and advisory services to mid-market retailers and logistics firms.

### q07
- Question: How often must forklift certification be renewed at Helios Logistics?
- Correct: True
- Abstained: False
- Retrieval score: 0.1998
- Answer: Forklift certification at Helios Logistics must be renewed every 24 months. (Page 2 of the helios_warehouse_safety_handbook.pdf)
- Sources:
  - helios_warehouse_safety_handbook.pdf page 2 (score 0.1998): Equipment and stacking Forklift certification must be renewed every 24 months. The maximum pallet stack height is 1.8 meters. Damaged pallets must be removed from service before the end of the shift. Incident reporting Any injury, spill, or near miss must be reported to the shift supervisor within 30 minutes. The lost-time injury target for 2026 is zero. First aid First aid kits are located at Aisles 3, 9, and 14.
  - helios_warehouse_safety_handbook.pdf page 1 (score 0.087): Helios Logistics Warehouse Safety Handbook Effective date: March 1, 2026 Facility: Building C, 90 Dockside Road, Newark, NJ Safety officer: Marisol Vega Purpose This handbook sets daily safety rules for warehouse associates, contractors, and visitors at the Newark facility. Required equipment All floor staff must wear steel-toe boots and a high-visibility vest. Gloves are required in cold storage. Cold storage is maintained between -18 C and -22 C.
  - northwind_q3_2026_financial_summary.pdf page 1 (score 0.021): Northwind Analytics, Inc. Q3 2026 Financial Summary Headquarters: 480 Market Street, Suite 1200, Seattle, WA Reporting period: July 1, 2026 through September 30, 2026 Leadership Chief Executive Officer: Priya Raman Chief Financial Officer: Daniel Okonkwo Chief Operating Officer: Luis Herrera Company overview Northwind Analytics sells planning software and advisory services to mid-market retailers and logistics firms.
  - northwind_q3_2026_financial_summary.pdf page 1 (score 0.0178): overview Northwind Analytics sells planning software and advisory services to mid-market retailers and logistics firms. The company employed 214 people at the end of Q3 2026. Revenue highlights Q3 2026 revenue was $18.4 million. Q3 2025 revenue was $15.1 million. Year-over-year revenue growth was 21.9 percent. Insight Cloud produced 62 percent of Q3 2026 revenue. Advisory Services produced 38 percent of Q3 2026 revenue.

### q08
- Question: What is the maximum pallet stack height at Helios Logistics?
- Correct: True
- Abstained: False
- Retrieval score: 0.2431
- Answer: The sentence that answers the question is:

"The maximum pallet stack height is 1.8 meters."

This is found in Excerpt 1, page 2 of the Helios Logistics warehouse safety handbook.
- Sources:
  - helios_warehouse_safety_handbook.pdf page 2 (score 0.2431): Equipment and stacking Forklift certification must be renewed every 24 months. The maximum pallet stack height is 1.8 meters. Damaged pallets must be removed from service before the end of the shift. Incident reporting Any injury, spill, or near miss must be reported to the shift supervisor within 30 minutes. The lost-time injury target for 2026 is zero. First aid First aid kits are located at Aisles 3, 9, and 14.
  - helios_warehouse_safety_handbook.pdf page 1 (score 0.0784): Helios Logistics Warehouse Safety Handbook Effective date: March 1, 2026 Facility: Building C, 90 Dockside Road, Newark, NJ Safety officer: Marisol Vega Purpose This handbook sets daily safety rules for warehouse associates, contractors, and visitors at the Newark facility. Required equipment All floor staff must wear steel-toe boots and a high-visibility vest. Gloves are required in cold storage. Cold storage is maintained between -18 C and -22 C.
  - atlas_ar7_inspection_drone_spec.pdf page 1 (score 0.0565): Atlas Robotics AR-7 Inspection Drone Specification Manufacturer location: Austin, TX Document date: May 4, 2026 Airframe and flight Flight time: 42 minutes Maximum range: 8.5 km Weight: 2.4 kg Ingress protection: IP54 Maximum wind resistance: 12 m/s Obstacle avoidance: 6-direction Environment Operating temperature: -10 C to 45 C
  - northwind_q3_2026_financial_summary.pdf page 1 (score 0.0189): Northwind Analytics, Inc. Q3 2026 Financial Summary Headquarters: 480 Market Street, Suite 1200, Seattle, WA Reporting period: July 1, 2026 through September 30, 2026 Leadership Chief Executive Officer: Priya Raman Chief Financial Officer: Daniel Okonkwo Chief Operating Officer: Luis Herrera Company overview Northwind Analytics sells planning software and advisory services to mid-market retailers and logistics firms.

### q09
- Question: Who is the safety officer at the Helios Logistics Newark facility?
- Correct: True
- Abstained: False
- Retrieval score: 0.395
- Answer: Marisol Vega is the safety officer at the Helios Logistics Newark facility. (Page 1 of the helios_warehouse_safety_handbook.pdf)
- Sources:
  - helios_warehouse_safety_handbook.pdf page 1 (score 0.395): Helios Logistics Warehouse Safety Handbook Effective date: March 1, 2026 Facility: Building C, 90 Dockside Road, Newark, NJ Safety officer: Marisol Vega Purpose This handbook sets daily safety rules for warehouse associates, contractors, and visitors at the Newark facility. Required equipment All floor staff must wear steel-toe boots and a high-visibility vest. Gloves are required in cold storage. Cold storage is maintained between -18 C and -22 C.
  - northwind_q3_2026_financial_summary.pdf page 1 (score 0.0958): Northwind Analytics, Inc. Q3 2026 Financial Summary Headquarters: 480 Market Street, Suite 1200, Seattle, WA Reporting period: July 1, 2026 through September 30, 2026 Leadership Chief Executive Officer: Priya Raman Chief Financial Officer: Daniel Okonkwo Chief Operating Officer: Luis Herrera Company overview Northwind Analytics sells planning software and advisory services to mid-market retailers and logistics firms.
  - northwind_q3_2026_financial_summary.pdf page 1 (score 0.017): overview Northwind Analytics sells planning software and advisory services to mid-market retailers and logistics firms. The company employed 214 people at the end of Q3 2026. Revenue highlights Q3 2026 revenue was $18.4 million. Q3 2025 revenue was $15.1 million. Year-over-year revenue growth was 21.9 percent. Insight Cloud produced 62 percent of Q3 2026 revenue. Advisory Services produced 38 percent of Q3 2026 revenue.

### q10
- Question: What is the missed appointment fee at Meridian Community Clinic?
- Correct: True
- Abstained: False
- Retrieval score: 0.211
- Answer: The missed appointment fee at Meridian Community Clinic is $35. (Page 2 of the meridian_clinic_billing_policy.pdf)
- Sources:
  - meridian_clinic_billing_policy.pdf page 2 (score 0.211): Appointments and bills The missed appointment fee is $35. The fee is waived when the patient gives at least 24 hours of notice. Patients may request an itemized bill, which is provided within 10 business days. Financial assistance Financial assistance is available when household income is below 250 percent of the federal poverty level. Records requests cost $0.25 per page after the first 25 pages.
  - meridian_clinic_billing_policy.pdf page 1 (score 0.1854): Meridian Community Clinic Billing and Insurance Policy Clinic address: 215 Willow Avenue, Portland, OR Billing director: Hannah Cho Policy date: January 15, 2026 Payment terms Patient balances are due 30 days from the statement date. Uninsured patients receive a 20 percent discount if the balance is paid within 14 days. Copays are collected at check-in. Accepted insurance The clinic accepts Cascade Health, Pacific Blue, SummitCare, and Medicare. Out-of-state Medicaid is not accepted except for emergency treatment.
  - meridian_clinic_billing_policy.pdf page 3 (score 0.0424): Contact The after-hours nurse line is (503) 555-0148. Billing questions can be directed to Hannah Cho through the clinic front desk. This policy is a fictional demonstration document for DocuQuery AI.

### q11
- Question: Which insurers does Meridian Community Clinic accept?
- Correct: True
- Abstained: False
- Retrieval score: 0.2414
- Answer: Meridian Community Clinic accepts Cascade Health, Pacific Blue, SummitCare, and Medicare. (Page 1 of the meridian_clinic_billing_policy.pdf)
- Sources:
  - meridian_clinic_billing_policy.pdf page 1 (score 0.2414): Meridian Community Clinic Billing and Insurance Policy Clinic address: 215 Willow Avenue, Portland, OR Billing director: Hannah Cho Policy date: January 15, 2026 Payment terms Patient balances are due 30 days from the statement date. Uninsured patients receive a 20 percent discount if the balance is paid within 14 days. Copays are collected at check-in. Accepted insurance The clinic accepts Cascade Health, Pacific Blue, SummitCare, and Medicare. Out-of-state Medicaid is not accepted except for emergency treatment.
  - meridian_clinic_billing_policy.pdf page 3 (score 0.0552): Contact The after-hours nurse line is (503) 555-0148. Billing questions can be directed to Hannah Cho through the clinic front desk. This policy is a fictional demonstration document for DocuQuery AI.
  - northwind_q3_2026_financial_summary.pdf page 3 (score 0.0476): Outlook Management issued Q4 2026 revenue guidance of $19.0 million to $19.6 million. The company expects Insight Cloud renewals to remain the main growth driver. Audit The independent auditor is Lang and Birch LLP. This summary is an internal fictional briefing prepared for DocuQuery AI demonstrations. It is not an official filing and does not describe a real company.

### q12
- Question: What is the after-hours nurse line for Meridian Community Clinic?
- Correct: True
- Abstained: False
- Retrieval score: 0.3088
- Answer: The after-hours nurse line for Meridian Community Clinic is (503) 555-0148. (Page 3 of the meridian_clinic_billing_policy.pdf document.)
- Sources:
  - meridian_clinic_billing_policy.pdf page 3 (score 0.3088): Contact The after-hours nurse line is (503) 555-0148. Billing questions can be directed to Hannah Cho through the clinic front desk. This policy is a fictional demonstration document for DocuQuery AI.
  - meridian_clinic_billing_policy.pdf page 1 (score 0.1894): Meridian Community Clinic Billing and Insurance Policy Clinic address: 215 Willow Avenue, Portland, OR Billing director: Hannah Cho Policy date: January 15, 2026 Payment terms Patient balances are due 30 days from the statement date. Uninsured patients receive a 20 percent discount if the balance is paid within 14 days. Copays are collected at check-in. Accepted insurance The clinic accepts Cascade Health, Pacific Blue, SummitCare, and Medicare. Out-of-state Medicaid is not accepted except for emergency treatment.
  - meridian_clinic_billing_policy.pdf page 2 (score 0.0213): Appointments and bills The missed appointment fee is $35. The fee is waived when the patient gives at least 24 hours of notice. Patients may request an itemized bill, which is provided within 10 business days. Financial assistance Financial assistance is available when household income is below 250 percent of the federal poverty level. Records requests cost $0.25 per page after the first 25 pages.
  - cedar_pine_store_operations_manual.pdf page 1 (score 0.0176): Cedar and Pine Home Goods Store Operations Manual Flagship store: 18 King Street, Burlington, VT Store manager: Elena Vasquez Manual date: February 2, 2026 Hours Monday to Saturday: 9:00 a.m. to 7:00 p.m. Sunday: 10:00 a.m. to 5:00 p.m. The store is closed on Thanksgiving Day and Christmas Day. Returns Standard returns are accepted within 45 days with a receipt. Gift receipts allow exchange only for 60 days.

### q13
- Question: What is the flight time of the Atlas AR-7 inspection drone?
- Correct: True
- Abstained: False
- Retrieval score: 0.3727
- Answer: The sentence that answers the question is:

"Flight time: 42 minutes"

This is a factual answer with page numbers, as it is directly stated in the excerpt.
- Sources:
  - atlas_ar7_inspection_drone_spec.pdf page 1 (score 0.3727): Atlas Robotics AR-7 Inspection Drone Specification Manufacturer location: Austin, TX Document date: May 4, 2026 Airframe and flight Flight time: 42 minutes Maximum range: 8.5 km Weight: 2.4 kg Ingress protection: IP54 Maximum wind resistance: 12 m/s Obstacle avoidance: 6-direction Environment Operating temperature: -10 C to 45 C
  - atlas_ar7_inspection_drone_spec.pdf page 2 (score 0.054): Imaging and power Camera: 48 MP stills and 4K/60 video Onboard storage: microSD up to 512 GB Battery: 6S 12,000 mAh Charge time: 95 minutes Commercial terms List price: $4,850 Warranty: 24 months Compatible software: Atlas FieldView 3.2 or later This specification is a fictional demonstration document for DocuQuery AI.
  - helios_warehouse_safety_handbook.pdf page 2 (score 0.0226): Equipment and stacking Forklift certification must be renewed every 24 months. The maximum pallet stack height is 1.8 meters. Damaged pallets must be removed from service before the end of the shift. Incident reporting Any injury, spill, or near miss must be reported to the shift supervisor within 30 minutes. The lost-time injury target for 2026 is zero. First aid First aid kits are located at Aisles 3, 9, and 14.

### q14
- Question: What is the list price of the AR-7 inspection drone?
- Correct: True
- Abstained: False
- Retrieval score: 0.2037
- Answer: The list price of the AR-7 inspection drone is $4,850. (Page 2 of the document excerpt)
- Sources:
  - atlas_ar7_inspection_drone_spec.pdf page 1 (score 0.2037): Atlas Robotics AR-7 Inspection Drone Specification Manufacturer location: Austin, TX Document date: May 4, 2026 Airframe and flight Flight time: 42 minutes Maximum range: 8.5 km Weight: 2.4 kg Ingress protection: IP54 Maximum wind resistance: 12 m/s Obstacle avoidance: 6-direction Environment Operating temperature: -10 C to 45 C
  - atlas_ar7_inspection_drone_spec.pdf page 2 (score 0.1232): Imaging and power Camera: 48 MP stills and 4K/60 video Onboard storage: microSD up to 512 GB Battery: 6S 12,000 mAh Charge time: 95 minutes Commercial terms List price: $4,850 Warranty: 24 months Compatible software: Atlas FieldView 3.2 or later This specification is a fictional demonstration document for DocuQuery AI.

### q15
- Question: Which software version is compatible with the AR-7 drone?
- Correct: True
- Abstained: False
- Retrieval score: 0.1216
- Answer: The compatible software version for the AR-7 drone is Atlas FieldView 3.2 or later. (Page 2 of the Atlas Robotics AR-7 Inspection Drone Specification document)
- Sources:
  - atlas_ar7_inspection_drone_spec.pdf page 1 (score 0.1216): Atlas Robotics AR-7 Inspection Drone Specification Manufacturer location: Austin, TX Document date: May 4, 2026 Airframe and flight Flight time: 42 minutes Maximum range: 8.5 km Weight: 2.4 kg Ingress protection: IP54 Maximum wind resistance: 12 m/s Obstacle avoidance: 6-direction Environment Operating temperature: -10 C to 45 C
  - atlas_ar7_inspection_drone_spec.pdf page 2 (score 0.0976): Imaging and power Camera: 48 MP stills and 4K/60 video Onboard storage: microSD up to 512 GB Battery: 6S 12,000 mAh Charge time: 95 minutes Commercial terms List price: $4,850 Warranty: 24 months Compatible software: Atlas FieldView 3.2 or later This specification is a fictional demonstration document for DocuQuery AI.
  - northwind_q3_2026_financial_summary.pdf page 1 (score 0.0305): Northwind Analytics, Inc. Q3 2026 Financial Summary Headquarters: 480 Market Street, Suite 1200, Seattle, WA Reporting period: July 1, 2026 through September 30, 2026 Leadership Chief Executive Officer: Priya Raman Chief Financial Officer: Daniel Okonkwo Chief Operating Officer: Luis Herrera Company overview Northwind Analytics sells planning software and advisory services to mid-market retailers and logistics firms.
  - northwind_q3_2026_financial_summary.pdf page 1 (score 0.0258): overview Northwind Analytics sells planning software and advisory services to mid-market retailers and logistics firms. The company employed 214 people at the end of Q3 2026. Revenue highlights Q3 2026 revenue was $18.4 million. Q3 2025 revenue was $15.1 million. Year-over-year revenue growth was 21.9 percent. Insight Cloud produced 62 percent of Q3 2026 revenue. Advisory Services produced 38 percent of Q3 2026 revenue.

### q16
- Question: What are the Sunday opening hours of the Cedar and Pine flagship store?
- Correct: True
- Abstained: False
- Retrieval score: 0.3441
- Answer: The Cedar and Pine flagship store is open on Sundays from 10:00 a.m. to 5:00 p.m. (Page 1 of the Cedar and Pine Home Goods store operations manual).
- Sources:
  - cedar_pine_store_operations_manual.pdf page 1 (score 0.3441): Cedar and Pine Home Goods Store Operations Manual Flagship store: 18 King Street, Burlington, VT Store manager: Elena Vasquez Manual date: February 2, 2026 Hours Monday to Saturday: 9:00 a.m. to 7:00 p.m. Sunday: 10:00 a.m. to 5:00 p.m. The store is closed on Thanksgiving Day and Christmas Day. Returns Standard returns are accepted within 45 days with a receipt. Gift receipts allow exchange only for 60 days.
  - cedar_pine_store_operations_manual.pdf page 2 (score 0.0619): Staff and cash handling Employees receive a 30 percent discount after 90 days of employment. A cash drop is required when a drawer exceeds $400. Inventory is counted on the last Sunday of each month. Loyalty program The loyalty program is called Pine Circle. Members earn 1 point per $1 spent. Redemption rate: 100 points equals $5. This manual is a fictional demonstration document for DocuQuery AI.
  - meridian_clinic_billing_policy.pdf page 3 (score 0.0393): Contact The after-hours nurse line is (503) 555-0148. Billing questions can be directed to Hannah Cho through the clinic front desk. This policy is a fictional demonstration document for DocuQuery AI.
  - meridian_clinic_billing_policy.pdf page 2 (score 0.0245): Appointments and bills The missed appointment fee is $35. The fee is waived when the patient gives at least 24 hours of notice. Patients may request an itemized bill, which is provided within 10 business days. Financial assistance Financial assistance is available when household income is below 250 percent of the federal poverty level. Records requests cost $0.25 per page after the first 25 pages.

### q17
- Question: What employee discount does Cedar and Pine offer, and when does it start?
- Correct: True
- Abstained: False
- Retrieval score: 0.0912
- Answer: Employees receive a 30 percent discount after 90 days of employment.

The employee discount offered by Cedar and Pine is 30 percent, and it starts after 90 days of employment.
- Sources:
  - cedar_pine_store_operations_manual.pdf page 1 (score 0.0912): Cedar and Pine Home Goods Store Operations Manual Flagship store: 18 King Street, Burlington, VT Store manager: Elena Vasquez Manual date: February 2, 2026 Hours Monday to Saturday: 9:00 a.m. to 7:00 p.m. Sunday: 10:00 a.m. to 5:00 p.m. The store is closed on Thanksgiving Day and Christmas Day. Returns Standard returns are accepted within 45 days with a receipt. Gift receipts allow exchange only for 60 days.
  - northwind_q3_2026_financial_summary.pdf page 3 (score 0.0834): Outlook Management issued Q4 2026 revenue guidance of $19.0 million to $19.6 million. The company expects Insight Cloud renewals to remain the main growth driver. Audit The independent auditor is Lang and Birch LLP. This summary is an internal fictional briefing prepared for DocuQuery AI demonstrations. It is not an official filing and does not describe a real company.
  - cedar_pine_store_operations_manual.pdf page 2 (score 0.0602): Staff and cash handling Employees receive a 30 percent discount after 90 days of employment. A cash drop is required when a drawer exceeds $400. Inventory is counted on the last Sunday of each month. Loyalty program The loyalty program is called Pine Circle. Members earn 1 point per $1 spent. Redemption rate: 100 points equals $5. This manual is a fictional demonstration document for DocuQuery AI.
  - meridian_clinic_billing_policy.pdf page 1 (score 0.0253): Meridian Community Clinic Billing and Insurance Policy Clinic address: 215 Willow Avenue, Portland, OR Billing director: Hannah Cho Policy date: January 15, 2026 Payment terms Patient balances are due 30 days from the statement date. Uninsured patients receive a 20 percent discount if the balance is paid within 14 days. Copays are collected at check-in. Accepted insurance The clinic accepts Cascade Health, Pacific Blue, SummitCare, and Medicare. Out-of-state Medicaid is not accepted except for emergency treatment.

### q18
- Question: How many Pine Circle points are needed to redeem $5?
- Correct: True
- Abstained: False
- Retrieval score: 0.2129
- Answer: 100 Pine Circle points are needed to redeem $5. (Page 2 of the Cedar Pine Store Operations Manual)
- Sources:
  - cedar_pine_store_operations_manual.pdf page 2 (score 0.2129): Staff and cash handling Employees receive a 30 percent discount after 90 days of employment. A cash drop is required when a drawer exceeds $400. Inventory is counted on the last Sunday of each month. Loyalty program The loyalty program is called Pine Circle. Members earn 1 point per $1 spent. Redemption rate: 100 points equals $5. This manual is a fictional demonstration document for DocuQuery AI.
  - cedar_pine_store_operations_manual.pdf page 1 (score 0.0351): Cedar and Pine Home Goods Store Operations Manual Flagship store: 18 King Street, Burlington, VT Store manager: Elena Vasquez Manual date: February 2, 2026 Hours Monday to Saturday: 9:00 a.m. to 7:00 p.m. Sunday: 10:00 a.m. to 5:00 p.m. The store is closed on Thanksgiving Day and Christmas Day. Returns Standard returns are accepted within 45 days with a receipt. Gift receipts allow exchange only for 60 days.

### q19
- Question: What was Northwind Analytics Q1 2026 revenue?
- Correct: True
- Abstained: True
- Retrieval score: 0.4094
- Answer: I cannot answer this from the uploaded documents. The retrieved pages do not contain enough supporting information.
- Sources:
  - northwind_q3_2026_financial_summary.pdf page 1 (score 0.4094): overview Northwind Analytics sells planning software and advisory services to mid-market retailers and logistics firms. The company employed 214 people at the end of Q3 2026. Revenue highlights Q3 2026 revenue was $18.4 million. Q3 2025 revenue was $15.1 million. Year-over-year revenue growth was 21.9 percent. Insight Cloud produced 62 percent of Q3 2026 revenue. Advisory Services produced 38 percent of Q3 2026 revenue.
  - northwind_q3_2026_financial_summary.pdf page 1 (score 0.257): Northwind Analytics, Inc. Q3 2026 Financial Summary Headquarters: 480 Market Street, Suite 1200, Seattle, WA Reporting period: July 1, 2026 through September 30, 2026 Leadership Chief Executive Officer: Priya Raman Chief Financial Officer: Daniel Okonkwo Chief Operating Officer: Luis Herrera Company overview Northwind Analytics sells planning software and advisory services to mid-market retailers and logistics firms.
  - northwind_q3_2026_financial_summary.pdf page 2 (score 0.1091): Operating results Q3 2026 operating expenses were $12.7 million. Q3 2026 net income was $3.2 million. Cash and cash equivalents on September 30, 2026 were $27.6 million. Customers The largest customer in Q3 2026 was Harbor Freight Cooperative, which accounted for 11 percent of quarterly revenue. No other customer accounted for more than 7 percent of quarterly revenue. Dividend The board approved a cash dividend of $0.18 per share. The dividend is payable on November 14, 2026 to shareholders of record on October 31, 2026.
  - northwind_q3_2026_financial_summary.pdf page 3 (score 0.0913): Outlook Management issued Q4 2026 revenue guidance of $19.0 million to $19.6 million. The company expects Insight Cloud renewals to remain the main growth driver. Audit The independent auditor is Lang and Birch LLP. This summary is an internal fictional briefing prepared for DocuQuery AI demonstrations. It is not an official filing and does not describe a real company.

### q20
- Question: Who is the chief executive officer of Atlas Robotics?
- Correct: True
- Abstained: True
- Retrieval score: 0.2934
- Answer: I cannot answer this from the uploaded documents. The retrieved pages do not contain enough supporting information.
- Sources:
  - northwind_q3_2026_financial_summary.pdf page 1 (score 0.2934): Northwind Analytics, Inc. Q3 2026 Financial Summary Headquarters: 480 Market Street, Suite 1200, Seattle, WA Reporting period: July 1, 2026 through September 30, 2026 Leadership Chief Executive Officer: Priya Raman Chief Financial Officer: Daniel Okonkwo Chief Operating Officer: Luis Herrera Company overview Northwind Analytics sells planning software and advisory services to mid-market retailers and logistics firms.
  - atlas_ar7_inspection_drone_spec.pdf page 1 (score 0.1157): Atlas Robotics AR-7 Inspection Drone Specification Manufacturer location: Austin, TX Document date: May 4, 2026 Airframe and flight Flight time: 42 minutes Maximum range: 8.5 km Weight: 2.4 kg Ingress protection: IP54 Maximum wind resistance: 12 m/s Obstacle avoidance: 6-direction Environment Operating temperature: -10 C to 45 C
  - atlas_ar7_inspection_drone_spec.pdf page 2 (score 0.0318): Imaging and power Camera: 48 MP stills and 4K/60 video Onboard storage: microSD up to 512 GB Battery: 6S 12,000 mAh Charge time: 95 minutes Commercial terms List price: $4,850 Warranty: 24 months Compatible software: Atlas FieldView 3.2 or later This specification is a fictional demonstration document for DocuQuery AI.
  - helios_warehouse_safety_handbook.pdf page 1 (score 0.0253): Helios Logistics Warehouse Safety Handbook Effective date: March 1, 2026 Facility: Building C, 90 Dockside Road, Newark, NJ Safety officer: Marisol Vega Purpose This handbook sets daily safety rules for warehouse associates, contractors, and visitors at the Newark facility. Required equipment All floor staff must wear steel-toe boots and a high-visibility vest. Gloves are required in cold storage. Cold storage is maintained between -18 C and -22 C.

### q21
- Question: Does Meridian Community Clinic offer dental implants?
- Correct: True
- Abstained: True
- Retrieval score: 0.2414
- Answer: I cannot answer this from the uploaded documents. The retrieved pages do not contain enough supporting information.
- Sources:
  - meridian_clinic_billing_policy.pdf page 1 (score 0.2414): Meridian Community Clinic Billing and Insurance Policy Clinic address: 215 Willow Avenue, Portland, OR Billing director: Hannah Cho Policy date: January 15, 2026 Payment terms Patient balances are due 30 days from the statement date. Uninsured patients receive a 20 percent discount if the balance is paid within 14 days. Copays are collected at check-in. Accepted insurance The clinic accepts Cascade Health, Pacific Blue, SummitCare, and Medicare. Out-of-state Medicaid is not accepted except for emergency treatment.
  - meridian_clinic_billing_policy.pdf page 3 (score 0.0552): Contact The after-hours nurse line is (503) 555-0148. Billing questions can be directed to Hannah Cho through the clinic front desk. This policy is a fictional demonstration document for DocuQuery AI.
  - northwind_q3_2026_financial_summary.pdf page 3 (score 0.0476): Outlook Management issued Q4 2026 revenue guidance of $19.0 million to $19.6 million. The company expects Insight Cloud renewals to remain the main growth driver. Audit The independent auditor is Lang and Birch LLP. This summary is an internal fictional briefing prepared for DocuQuery AI demonstrations. It is not an official filing and does not describe a real company.

### q22
- Question: What was Helios Logistics annual revenue in 2025?
- Correct: True
- Abstained: True
- Retrieval score: 0.2079
- Answer: I cannot answer this from the uploaded documents. The retrieved pages do not contain enough supporting information.
- Sources:
  - northwind_q3_2026_financial_summary.pdf page 1 (score 0.2079): overview Northwind Analytics sells planning software and advisory services to mid-market retailers and logistics firms. The company employed 214 people at the end of Q3 2026. Revenue highlights Q3 2026 revenue was $18.4 million. Q3 2025 revenue was $15.1 million. Year-over-year revenue growth was 21.9 percent. Insight Cloud produced 62 percent of Q3 2026 revenue. Advisory Services produced 38 percent of Q3 2026 revenue.
  - helios_warehouse_safety_handbook.pdf page 1 (score 0.1172): Helios Logistics Warehouse Safety Handbook Effective date: March 1, 2026 Facility: Building C, 90 Dockside Road, Newark, NJ Safety officer: Marisol Vega Purpose This handbook sets daily safety rules for warehouse associates, contractors, and visitors at the Newark facility. Required equipment All floor staff must wear steel-toe boots and a high-visibility vest. Gloves are required in cold storage. Cold storage is maintained between -18 C and -22 C.
  - northwind_q3_2026_financial_summary.pdf page 2 (score 0.0496): Operating results Q3 2026 operating expenses were $12.7 million. Q3 2026 net income was $3.2 million. Cash and cash equivalents on September 30, 2026 were $27.6 million. Customers The largest customer in Q3 2026 was Harbor Freight Cooperative, which accounted for 11 percent of quarterly revenue. No other customer accounted for more than 7 percent of quarterly revenue. Dividend The board approved a cash dividend of $0.18 per share. The dividend is payable on November 14, 2026 to shareholders of record on October 31, 2026.
  - northwind_q3_2026_financial_summary.pdf page 3 (score 0.0331): Outlook Management issued Q4 2026 revenue guidance of $19.0 million to $19.6 million. The company expects Insight Cloud renewals to remain the main growth driver. Audit The independent auditor is Lang and Birch LLP. This summary is an internal fictional briefing prepared for DocuQuery AI demonstrations. It is not an official filing and does not describe a real company.

### q23
- Question: How many retail stores does Cedar and Pine operate nationwide?
- Correct: True
- Abstained: True
- Retrieval score: 0.1289
- Answer: I cannot answer this from the uploaded documents. The retrieved pages do not contain enough supporting information.
- Sources:
  - cedar_pine_store_operations_manual.pdf page 1 (score 0.1289): Cedar and Pine Home Goods Store Operations Manual Flagship store: 18 King Street, Burlington, VT Store manager: Elena Vasquez Manual date: February 2, 2026 Hours Monday to Saturday: 9:00 a.m. to 7:00 p.m. Sunday: 10:00 a.m. to 5:00 p.m. The store is closed on Thanksgiving Day and Christmas Day. Returns Standard returns are accepted within 45 days with a receipt. Gift receipts allow exchange only for 60 days.
  - northwind_q3_2026_financial_summary.pdf page 3 (score 0.059): Outlook Management issued Q4 2026 revenue guidance of $19.0 million to $19.6 million. The company expects Insight Cloud renewals to remain the main growth driver. Audit The independent auditor is Lang and Birch LLP. This summary is an internal fictional briefing prepared for DocuQuery AI demonstrations. It is not an official filing and does not describe a real company.
  - cedar_pine_store_operations_manual.pdf page 2 (score 0.0425): Staff and cash handling Employees receive a 30 percent discount after 90 days of employment. A cash drop is required when a drawer exceeds $400. Inventory is counted on the last Sunday of each month. Loyalty program The loyalty program is called Pine Circle. Members earn 1 point per $1 spent. Redemption rate: 100 points equals $5. This manual is a fictional demonstration document for DocuQuery AI.

### q24
- Question: What is the personal email address of Priya Raman?
- Correct: True
- Abstained: True
- Retrieval score: 0.1461
- Answer: I cannot answer this from the uploaded documents. The retrieved pages do not contain enough supporting information.
- Sources:
  - northwind_q3_2026_financial_summary.pdf page 1 (score 0.1461): Northwind Analytics, Inc. Q3 2026 Financial Summary Headquarters: 480 Market Street, Suite 1200, Seattle, WA Reporting period: July 1, 2026 through September 30, 2026 Leadership Chief Executive Officer: Priya Raman Chief Financial Officer: Daniel Okonkwo Chief Operating Officer: Luis Herrera Company overview Northwind Analytics sells planning software and advisory services to mid-market retailers and logistics firms.
  - meridian_clinic_billing_policy.pdf page 1 (score 0.0463): Meridian Community Clinic Billing and Insurance Policy Clinic address: 215 Willow Avenue, Portland, OR Billing director: Hannah Cho Policy date: January 15, 2026 Payment terms Patient balances are due 30 days from the statement date. Uninsured patients receive a 20 percent discount if the balance is paid within 14 days. Copays are collected at check-in. Accepted insurance The clinic accepts Cascade Health, Pacific Blue, SummitCare, and Medicare. Out-of-state Medicaid is not accepted except for emergency treatment.
