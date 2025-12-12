# Calculate the customer's due amount

bill_amount = float(input("Enter the total bill amount: "))
amount_paid = float(input("Enter the amount paid by the customer: "))

due = bill_amount - amount_paid

print("The customer still owes:", due)
