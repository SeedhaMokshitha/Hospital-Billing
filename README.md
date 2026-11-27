# Hospital-Billing
# Case Study: Hospital Billing and Patient Classification

## 1. Problem Statement
Develop a Python program to calculate hospital bills using consultation, diagnostic, and treatment charges. Apply concessions based on the total bill, validate billing constraints, and classify patients based on their final payable amount.

## 2. Objectives
- Calculate total hospital charges.
- Apply concessions based on billing rules.
- Validate that charges are not negative.
- Calculate the final payable amount.
- Classify the patient bill into Low, Medium, or High.

## 3. Assumptions
- All charges must be non-negative.
- The concession is based on the total bill.
- Bills of ₹10,000 or above receive a 15% concession.
- Bills of ₹5,000 to ₹9,999.99 receive a 10% concession.
- Bills below ₹5,000 receive no concession.
- Classification is based on the final bill amount:
  - ₹2,000 or less: Low Bill
  - ₹2,000.01 to ₹7,500: Medium Bill
  - Above ₹7,500: High Bill
- Input charges are entered as numeric values.

## 4. Algorithm
1. Start.
2. Read patient name and patient ID.
3. Read consultation, diagnostic, and treatment charges.
4. Check whether any charge is negative.
5. If any charge is negative, display an error message.
6. Otherwise, calculate the total bill.
7. Apply concession percentage based on the total bill.
8. Calculate concession amount.
9. Calculate the final bill.
10. Classify the patient bill as Low, Medium, or High.
11. Display all billing details.
12. Stop.

## 5. Flowchart

```mermaid
flowchart TD
    A([Start]) --> B[/Enter patient name and ID/]
    B --> C[/Enter consultation, diagnostic and treatment charges/]
    C --> D{Any charge negative?}
    D -- Yes --> E[/Display invalid charge error/]
    E --> K([Stop])
    D -- No --> F[Calculate total bill]
    F --> G{Total bill >= 10000?}
    G -- Yes --> H[Apply 15% concession]
    G -- No --> I{Total bill >= 5000?}
    I -- Yes --> J[Apply 10% concession]
    I -- No --> L[Apply 0% concession]
    H --> M[Calculate final bill]
    J --> M
    L --> M
    M --> N{Final bill <= 2000?}
    N -- Yes --> O[Classify as Low Bill]
    N -- No --> P{Final bill <= 7500?}
    P -- Yes --> Q[Classify as Medium Bill]
    P -- No --> R[Classify as High Bill]
    O --> S[/Display bill and classification/]
    Q --> S
    R --> S
    S --> K
```

## 6. Pseudocode

```text
START

INPUT patient_name
INPUT patient_id
INPUT consultation
INPUT diagnostic
INPUT treatment

IF consultation < 0 OR diagnostic < 0 OR treatment < 0 THEN
    PRINT "Invalid charges"
ELSE
    total_bill = consultation + diagnostic + treatment

    IF total_bill >= 10000 THEN
        concession_rate = 15
    ELSE IF total_bill >= 5000 THEN
        concession_rate = 10
    ELSE
        concession_rate = 0
    END IF

    concession = total_bill * concession_rate / 100
    final_bill = total_bill - concession

    IF final_bill <= 2000 THEN
        category = "Low Bill"
    ELSE IF final_bill <= 7500 THEN
        category = "Medium Bill"
    ELSE
        category = "High Bill"
    END IF

    PRINT total_bill
    PRINT concession
    PRINT final_bill
    PRINT category
END IF

STOP
```

## 7. Python Source Code
The program is available in `hospital_billing.py` in this folder.

## 8. Test Cases

| Test | Consultation | Diagnostic | Treatment | Expected concession | Expected classification |
|---|---:|---:|---:|---|
| 1 | 500 | 500 | 500 | 0% | Low Bill |
| 2 | 500 | 1500 | 4500 | 10% | Medium Bill |
| 3 | 2000 | 3000 | 6000 | 15% | Medium Bill |
| 4 | 5000 | 3000 | 4000 | 15% | High Bill |
| 5 | -100 | 500 | 1000 | Invalid charge | Error |

## 9. Sample Output

```text
===== HOSPITAL BILLING SYSTEM =====
Enter patient name: Ravi
Enter patient ID: P101
Enter consultation charge: ₹ 500
Enter diagnostic charge: ₹ 1500
Enter treatment charge: ₹ 4500

===== BILL DETAILS =====
Patient Name: Ravi
Patient ID: P101
Consultation Charge: ₹ 500.0
Diagnostic Charge: ₹ 1500.0
Treatment Charge: ₹ 4500.0
Total Bill: ₹ 6500.0
Concession Rate: 10 %
Concession Amount: ₹ 650.0
Final Amount: ₹ 5850.0
Patient Classification: Medium Bill
```

## 10. Conclusion
This program calculates hospital charges, applies conditional concessions, validates negative charges, and classifies the final bill. It demonstrates Python input/output, arithmetic operations, conditional statements, and basic validation.
