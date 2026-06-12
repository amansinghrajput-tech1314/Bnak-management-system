import bcrypt
from database import DatabaseConnection

class AuthService:
    def __init__(self):
        self.db_conn = DatabaseConnection()

    def hash_password(self, password: str) -> str:
        salt = bcrypt.gensalt()
        return bcrypt.hashpw(password.encode('utf-8'), salt).decode('utf-8')

    def verify_password(self, password: str, hashed: str) -> bool:
        return bcrypt.checkpw(password.encode('utf-8'), hashed.encode('utf-8'))

    def authenticate(self, account_number, password):
        connection = self.db_conn.get_connection()
        if not connection:
            return None
        try:
            cursor = connection.cursor(dictionary=True)
            cursor.execute("SELECT * FROM accounts WHERE account_number = %s", (account_number,))
            user = cursor.fetchone()
            
            if user and self.verify_password(password, user['password_hash']):
                return user
            return None
        finally:
            if connection.is_connected():
                cursor.close()
                connection.close()

    def ensure_admin_exists(self):
        connection = self.db_conn.get_connection()
        if not connection:
            return
        try:
            cursor = connection.cursor()
            cursor.execute("SELECT * FROM accounts WHERE is_admin = TRUE")
            if not cursor.fetchone():
                admin_pw = self.hash_password("admin123")
                cursor.execute(
                    """INSERT INTO accounts (account_number, account_holder, account_type, balance, email, phone, password_hash, is_admin)
                       VALUES (%s, %s, %s, %s, %s, %s, %s, %s)""",
                    ("0000000000", "System Administrator", "Admin", 0.00, "admin@nexus.com", "0000000000", admin_pw, True)
                )
                connection.commit()
                print("[System Initialization]: Default administrator provisioned (Acc: 0000000000 / Pw: admin123).")
        finally:
            if connection.is_connected():
                cursor.close()
                connection.close()