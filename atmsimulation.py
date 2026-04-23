import datetime

# Global Variables
balance = 1000.0  # Initial starting balance
# transaction_history = [ {"type": "Deposit/Withdraw", "amount": 0, "date": "timestamp", "balance": 0} ]
transaction_history = []

def show_balance():
    print("\n" + "="*30)
    print(f"💰 CURRENT BALANCE: {balance} Rs.")
    print("="*30)

def deposit_money():
    global balance
    print("\n--- 📥 DEPOSIT MONEY ---")
    try:
        amount = float(input("Enter amount to deposit: "))
        if amount > 0:
            balance += amount
            # Record the transaction
            add_to_statement("Deposit", amount)
            print(f"✅ Successfully deposited {amount} Rs.")
        else:
            print("❌ Error: Amount must be greater than zero.")
    except ValueError:
        print("❗ Invalid input: Please enter a numeric value.")

def withdraw_money():
    global balance
    print("\n--- 📤 WITHDRAW MONEY ---")
    try:
        amount = float(input("Enter amount to withdraw: "))
        if amount > balance:
            print(f"❌ Transaction Failed: Insufficient Balance (Current: {balance} Rs.)")
        elif amount <= 0:
            print("❌ Error: Amount must be greater than zero.")
        else:
            balance -= amount
            # Record the transaction
            add_to_statement("Withdrawal", amount)
            print(f"✅ Successfully withdrawn {amount} Rs.")
    except ValueError:
        print("❗ Invalid input: Please enter a numeric value.")

def add_to_statement(action_type, amount):
    """Helper function to record transactions in the history list."""
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    transaction_history.append({
        "date": timestamp,
        "type": action_type,
        "amount": amount,
        "new_balance": balance
    })

def show_statement():
    print("\n" + "★"*10 + " MINI STATEMENT " + "★"*10)
    if not transaction_history:
        print("No transactions recorded yet.")
    else:
        print(f"{'Date & Time':<20} | {'Type':<12} | {'Amount':<10} | {'Balance':<10}")
        print("-" * 65)
        for txn in transaction_history:
            print(f"{txn['date']:<20} | {txn['type']:<12} | {txn['amount']:<10} | {txn['new_balance']:<10}")
    print("-" * 65)

def atm_menu():
    while True:
        print("\n" + "🏛️  WELCOME TO PYTHON BANKING")
        print("1. 💰 Check Balance")
        print("2. 📥 Deposit Money")
        print("3. 📤 Withdraw Money")
        print("4. 📋 View Statement")
        print("5. 🚪 Exit")
        
        choice = input("\nPlease select an option (1-5): ")
        
        if choice == '1':
            show_balance()
        elif choice == '2':
            deposit_money()
        elif choice == '3':
            withdraw_money()
        elif choice == '4':
            show_statement()
        elif choice == '5':
            print("\nThank you for using our ATM. Have a great day!")
            break
        else:
            print("❗ Invalid choice. Please select 1-5.")

if __name__ == "__main__":
    atm_menu()