# Hospital Billing and Patient Classification

print("===== HOSPITAL BILLING SYSTEM =====")

# Input patient details
patient_name = input("Enter patient name: ")
patient_id = input("Enter patient ID: ")

# Input charges
consultation = float(input("Enter consultation charge: ₹"))
diagnostic = float(input("Enter diagnostic charge: ₹"))
treatment = float(input("Enter treatment charge: ₹"))

# Validate charges
if consultation < 0 or diagnostic < 0 or treatment < 0:
    print("Error: Charges cannot be negative.")

else:
    # Calculate total bill
    total_bill = consultation + diagnostic + treatment

    # Apply concession policy
    if total_bill >= 10000:
        concession_rate = 15
    elif total_bill >= 5000:
        concession_rate = 10
    else:
        concession_rate = 0

    concession_amount = total_bill * concession_rate / 100
    final_bill = total_bill - concession_amount

    # Patient classification based on final bill
    if final_bill <= 2000:
        category = "Low Bill"
    elif final_bill <= 7500:
        category = "Medium Bill"
    else:
        category = "High Bill"

    # Display bill
    print("\n===== BILL DETAILS =====")
    print("Patient Name:", patient_name)
    print("Patient ID:", patient_id)
    print("Consultation Charge: ₹", consultation)
    print("Diagnostic Charge: ₹", diagnostic)
    print("Treatment Charge: ₹", treatment)
    print("Total Bill: ₹", total_bill)
    print("Concession Rate:", concession_rate, "%")
    print("Concession Amount: ₹", concession_amount)
    print("Final Amount: ₹", final_bill)
    print("Patient Classification:", category)
