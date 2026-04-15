balance = 50000
withdraw_count = 0

while True:
    try:
        amount = int(input("Enter amount to withdraw (0 to exit): "))

        # Exit condition
        if amount == 0:
            print("Transaction ended.")
            break

        # Invalid amount (negative or zero)
        if amount < 0:
            print("Invalid amount!")
            continue

        # Limit per transaction
        if amount > 10000:
            print("You cannot withdraw more than 10,000 KRW at once.")
            continue

        # Insufficient funds
        if amount > balance:
            print("Insufficient funds!")
            continue

        # Valid withdrawal
        balance -= amount
        withdraw_count += 1
        print(f"Withdrawal successful! Remaining balance: KRW {balance}")

    except ValueError:
        print("Error: Please enter numbers only.")

# Final summary
print("=" * 40)
print("Total successful withdrawals:", withdraw_count)
print("Final balance: KRW", balance)
print("=" * 40)