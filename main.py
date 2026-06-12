from services.auth_service import AuthService
from services.bank_service import BankService
from services.admin_service import AdminService

def get_positive_float(prompt):
    while True:
        try:
            val = float(input(prompt))
            if val < 0:
                print("Value cannot be negative.")
                continue
            return val
        except ValueError:
            print("Invalid numeric signature entry.")

def run_customer_portal(user, bank_service):
    acc_num = user['account_number']
    while True:
        print(f"\n>>> CUSTOMER HUB | Welcome, {user['account_holder']} <<<")
        print("1. Deposit Cash")
        print("2. Withdraw Cash")
        print("3. Audit Real-time Balances")
        print("4. View Detailed Transaction Logs")
        print("5. Log Out")
        
        choice = input("Enter option: ").strip()
        if choice == '1':
            amt = get_positive_float("Enter deposit quantum: ")
            bank_service.execute_transaction(acc_num, amt, 'DEPOSIT')
        elif choice == '2':
            amt = get_positive_float("Enter withdrawal quantum: ")
            bank_service.execute_transaction(acc_num, amt, 'WITHDRAWAL')
        elif choice == '3':
            txs = bank_service.get_transaction_history(acc_num)
            current_bal = txs[0].balance_after if txs else user['balance']
            print(f"\n[Balance]: Your verified balance reads: ${current_bal:,.2f}")
        elif choice == '4':
            txs = bank_service.get_transaction_history(acc_num)
            print("\n" + "-"*50 + "\nTRANSACTIONAL LEDGER TRAIL\n" + "-"*50)
            for tx in txs:
                print(tx.to_row())
        elif choice == '5':
            print("\nLogging out of customer core profile...")
            break

def run_admin_portal(admin_service):
    while True:
        print("\n>>>> SYSTEM ADMINISTRATION MONITOR INTERFACE <<<<")
        print("1. View Full Matrix System Accounts")
        print("2. Export System Financials to CSV")
        print("3. Terminate/Purge Target Account Identity")
        print("4. Log Out")
        
        choice = input("Enter administrative path routing index: ").strip()
        if choice == '1':
            admin_service.list_all_accounts()
        elif choice == '2':
            admin_service.export_accounts_to_csv()
        elif choice == '3':
            target = input("Input target profile index hash to completely destroy: ").strip()
            confirm = input(f"Confirm absolute wipe of {target}? (yes/no): ").lower()
            if confirm == 'yes':
                if admin_service.delete_account(target):
                    print("[Success]: Profile erased.")
                else:
                    print("[Fail]: Profile matching reference index not located.")
        elif choice == '4':
            print("\nDisconnecting admin terminals safely...")
            break

def main():
    auth = AuthService()
    bank = BankService()
    admin = AdminService()
    
    auth.ensure_admin_exists()

    while True:
        print("\n" + "="*50)
        print("          NEXUS DIGITAL CENTRAL BANK CORP")
        print("="*50)
        print("1. Authenticate / Login to Account")
        print("2. Open a New Bank Account")
        print("3. Shut down Application Terminal")
        print("="*50)
        
        choice = input("Select path: ").strip()
        
        if choice == '1':
            acc = input("Account Number Verification String: ").strip()
            pw = input("Secure Key Entry Password: ").strip()
            user = auth.authenticate(acc, pw)
            
            if user:
                print("\n[Authentication Verified]: Security token matched.")
                if user['is_admin']:
                    run_admin_portal(admin)
                else:
                    run_customer_portal(user, bank)
            else:
                print("\n[Security Warning]: Access Denied. Credentials mismatch.")

        elif choice == '2':
            print("\n--- Account Application Wizard ---")
            name = input("Legal Account Holder Name: ").strip()
            acc_type = input("Account Type (Savings/Current): ").strip()
            deposit = get_positive_float("Opening Balance Allocation Minimum: ")
            email = input("Contact Email Address: ").strip()
            phone = input("Contact Phone Number: ").strip()
            pw_raw = input("Establish Access Account Password: ").strip()
            
            if name and email and phone and pw_raw:
                hashed_pw = auth.hash_password(pw_raw)
                bank.create_user_account(name, acc_type, deposit, email, phone, hashed_pw)
            else:
                print("\n[Input Validation Error]: Fields cannot remain blank during creation.")

        elif choice == '3':
            print("\nPowering down system operations components safely... Goodbye.")
            break
        else:
            print("\nInvalid operation selection.")

if __name__ == "__main__":
    main()