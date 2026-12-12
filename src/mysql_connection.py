import mysql.connector
from getpass import getpass

def create_connection():
    try:
        password = getpass("Enter MySQL root password: ")

        connection = mysql.connector.connect(
            host="localhost",
            port=3306,
            user="root",
            password=password,
            database="retail_inventory_db"
        )

        print("MySQL connected successfully!")
        return connection

    except mysql.connector.Error as error:
        print("Connection failed:", error)
        return None