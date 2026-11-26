
import mysql.connector

def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Selvi@2007",
        database="expense_tracker"
    )
