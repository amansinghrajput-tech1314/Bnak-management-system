import csv
from database import DatabaseConnection
from models.account import Account

class AdminService:
    def __init__(self):
        self.db_conn = DatabaseConnection()

    def list_all_accounts(self):
        connection = self.db_conn.get_connection()
        if not connection:
            return
        try:
            cursor = connection.cursor(dictionary=True)
            cursor.execute("SELECT account_number, account_holder, account_type, balance, email, phone, is_admin FROM accounts")
            users = cursor.fetchall()
            print("\n" + "="*80 + "\nGLOBAL SYSTEM REGISTRY METRICS\n" + "="*80)
            for user in users:
                acc = Account(user['account_number'], user['account_holder'], user['account_type'], user['balance'], user['email'], user['phone'], user['is_admin'])
                for k, v in acc.to_dict().items():
                    print(f"{k}: {v}")
                print("-" * 40)
        finally:
            if connection.is_connected():
                cursor.close()
                connection.close()

    def export_accounts_to_csv(self, filename="bank_accounts_report.csv"):
        connection = self.db_conn.get_connection()
        if not connection:
            return
        try:
            cursor = connection.cursor(dictionary=True)
            cursor.execute("SELECT account_number, account_holder, account_type, balance, email, phone FROM accounts")
            records = cursor.fetchall()
            
            if not records:
                print("\n[Export Error]: No dataset profiles registered to write.")
                return

            with open(filename, mode='w', newline='', encoding='utf-8') as file:
                writer = csv.DictWriter(file, fieldnames=["account_number", "account_holder", "account_type", "balance", "email", "phone"])
                writer.writeheader()
                for rec in records:
                    rec['balance'] = float(rec['balance'])
                    writer.writerow(rec)
            print(f"\n[Success]: Financial data report printed safely to: '{filename}'")
        except Exception as e:
            print(f"\n[File Output IO Error]: {e}")
        finally:
            if connection.is_connected():
                cursor.close()
                connection.close()

    def delete_account(self, account_number):
        connection = self.db_conn.get_connection()
        if not connection:
            return False
        try:
            cursor = connection.cursor()
            cursor.execute("DELETE FROM accounts WHERE account_number = %s", (account_number,))
            connection.commit()
            return cursor.rowcount > 0
        finally:
            if connection.is_connected():
                cursor.close()
                connection.close()