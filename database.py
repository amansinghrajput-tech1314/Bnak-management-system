import mysql.connector
from mysql.connector import Error

class DatabaseConnection:
    def __init__(self):
        self.config = {
            'host': 'localhost',
            'user': 'root',       
            'password': '', # <-- XAMPP ke liye ise BILKUL KHALI chodein (quotes ke beech mein space bhi mat dena)
            'database': 'bank_db'
        }

    def get_connection(self):
        try:
            connection = mysql.connector.connect(**self.config)
            if connection.is_connected():
                return connection
        except Error as e:
            print(f"\n[Database Error]: Connection failure: {e}")
            return None