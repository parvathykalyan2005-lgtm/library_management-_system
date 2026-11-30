import mysql.connector
from mysql.connector import Error

DB_CONFIG = {
    "host": "127.0.0.1",
    "port": 3306,
    "user": "root",
    "password": "root",
    "database": "library_db",
    "connection_timeout": 5,
    "use_pure": True
}


def get_connection():
    try:
        connection = mysql.connector.connect(**DB_CONFIG)
        return connection

    except Error as e:
        print("Database connection failed:", repr(e))
        return None


def test_connection():
    connection = get_connection()

    if connection is None:
        return False

    print("Database connected successfully!")

    connection.close()
    return True