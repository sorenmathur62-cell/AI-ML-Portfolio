# Credit Card Fraud Detection Project

print("Welcome to Credit Card Fraud Detection!")

# Transaction details
transaction_amount = int(input("Enter transaction amount: "))

location = input("Enter transaction location: ")

merchant = input("Enter merchant name: ")

# Display transaction information
print("Transaction Amount:", transaction_amount)
print("Transaction Location:", location)
print("Merchant:", merchant)
# Fraud Detection Logic

# Fraud Detection Logic

# Fraud Detection Logic

# Fraud Detection Logic

usual_location = "Jaipur"

if transaction_amount > 10000 and location != usual_location:
    print("High Risk Transaction Detected!")

elif transaction_amount > 10000 or location != usual_location:
    print("Warning! Transaction Needs Verification.")

else:
    print("Transaction is Normal.")
    # Location Verification

# Fraud Detection Logic

usual_location = "Jaipur"

if transaction_amount > 10000 and location != usual_location:
    print("High Risk Transaction Detected!")

elif transaction_amount > 10000 or location != usual_location:
    print("Warning! Transaction Needs Verification.")

else:
    print("Transaction is Normal.")
# Payment Verification

payment_verified = True

if not payment_verified:
    print("Payment Verification Required.")
else:
    print("Payment Successful.")