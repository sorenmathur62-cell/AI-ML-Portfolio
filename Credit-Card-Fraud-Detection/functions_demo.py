def check_transaction(amount):

    if amount > 10000:
        print("Warning! Suspicious Transaction.")
    else:
        print("Transaction is Normal.")


check_transaction(15000)
check_transaction(5000)