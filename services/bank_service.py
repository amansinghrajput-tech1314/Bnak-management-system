import random
from database import DatabaseConnection
from models.transaction import Transaction
from mysql.connector import Error

class BankService:
    def __init__(self):
        self.db_conn = DatabaseConnection()

    def generate_unique_account_number(self):
        connection = self.db_conn.get_connection()
        if not connection:
            return str(random.randint(1000000000, 9999999999))
        try:
            cursor = connection.cursor()
            while True:
                num = str(random.randint(1000000000, 9999999999))
                cursor.execute("SELECT account_number FROM accounts WHERE account_number = %s", (num,))
                if not cursor.fetchone():
                    return num
        finally:
            cursor.close()
            connection.close()

    def create_user_account(self, name, acc_type, initial_deposit, email, phone, hashed_pw):
        if initial_deposit < 0:
            print("\n[Validation Error]: Opening balance cannot be negative.")
            return None

        acc_num = self.generate_unique_account_number()
        connection = self.db_conn.get_connection()
        if not connection:
            return None

        try:
            cursor = connection.cursor()
            cursor.execute(
                """INSERT INTO accounts (account_number, account_holder, account_type, balance, email, phone, password_hash) 
                   VALUES (%s, %s, %s, %s, %s, %s, %s)""",
                (acc_num, name, acc_type, initial_deposit, email, phone, hashed_pw)
            )
            cursor.execute(
                """INSERT INTO transactions (account_number, transaction_type, amount, balance_after) 
                   VALUES (%s, 'INITIAL_DEPOSIT', %s, %s)""",
                (acc_num, initial_deposit, initial_deposit)
            )
            connection.commit()
            print(f"\n[Success]: Account Provisioned! Account Number: {acc_num}")
            return acc_num
        except Error as e:
            print(f"\n[Database Transaction Aborted]: {e}")
            connection.rollback()
            return None
        finally:
            if connection.is_connected():
                cursor.close()
                connection.close()

    def execute_transaction(self, account_number, amount, tx_type):
        connection = self.db_conn.get_connection()
        if not connection:
            return False
        try:
            cursor = connection.cursor()
            cursor.execute("SELECT balance FROM accounts WHERE account_number = %s FOR UPDATE", (account_number,))
            res = cursor.fetchone()
            if not res:
                print("\n[Error]: Account context lookup cleared empty.")
                return False

            current_balance = float(res[0])
            if tx_type == 'WITHDRAWAL' and current_balance < amount:
                print(f"\n[Transaction Aborted]: Insufficient funds. Balance: ${current_balance:,.2f}")
                return False

            new_balance = current_balance + amount if tx_type == 'DEPOSIT' else current_balance - amount
            
            cursor.execute("UPDATE accounts SET balance = %s WHERE account_number = %s", (new_balance, account_number))
            cursor.execute(
                """INSERT INTO transactions (account_number, transaction_type, amount, balance_after) 
                   VALUES (%s, %s, %s, %s)""",
                (account_number, tx_type, amount, new_balance)
            )
            connection.commit()
            print(f"\n[Success]: {tx_type} of ${amount:,.2f} complete. Current Balance: ${new_balance:,.2f}")
            return True
        except Error as e:
            print(f"\n[Critical System Core Rollback]: Execution broken. {e}")
            connection.rollback()
            return False
        finally:
            if connection.is_connected():
                cursor.close()
                connection.close()

    def get_transaction_history(self, account_number):
        connection = self.db_conn.get_connection()
        if not connection:
            return []
        try:
            cursor = connection.cursor()
            cursor.execute("SELECT * FROM transactions WHERE account_number = %s ORDER BY timestamp DESC", (account_number,))
            rows = cursor.fetchall()
            return [Transaction(*row) for row in rows]
        finally:
            if connection.is_connected():
                cursor.close()
                connection.close()