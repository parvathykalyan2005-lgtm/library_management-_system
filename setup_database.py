import mysql.connector
from mysql.connector import Error

connection = None
cursor = None

try:
    connection = mysql.connector.connect(
        host="127.0.0.1",
        port=3306,
        user="root",
        password="root",
        connection_timeout=5,
        use_pure=True
    )

    print("MySQL Server connected successfully!")

    cursor = connection.cursor()

    # Create database
    cursor.execute(
        "CREATE DATABASE IF NOT EXISTS library_db"
    )

    cursor.execute("USE library_db")

    # Create books table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS books (
            book_id INT AUTO_INCREMENT PRIMARY KEY,
            title VARCHAR(150) NOT NULL,
            author VARCHAR(100) NOT NULL,
            category VARCHAR(100),
            total_quantity INT NOT NULL,
            available_quantity INT NOT NULL
        )
    """)

    # Create members table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS members (
            member_id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(100) NOT NULL,
            email VARCHAR(150) UNIQUE,
            phone VARCHAR(20),
            join_date DATE NOT NULL
        )
    """)

    # Create issued books table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS issued_books (
            issue_id INT AUTO_INCREMENT PRIMARY KEY,
            book_id INT NOT NULL,
            member_id INT NOT NULL,
            issue_date DATE NOT NULL,
            return_date DATE,
            status ENUM('Issued', 'Returned')
                DEFAULT 'Issued',

            FOREIGN KEY (book_id)
                REFERENCES books(book_id),

            FOREIGN KEY (member_id)
                REFERENCES members(member_id)
        )
    """)

    connection.commit()

    print("Database created successfully!")
    print("Tables created successfully!")

    cursor.execute("SHOW TABLES")

    print("\nAvailable tables:")
    for table in cursor.fetchall():
        print(table[0])

except Error as e:
    print("Database setup failed!")
    print("Error:", repr(e))

finally:
    if cursor:
        cursor.close()

    if connection and connection.is_connected():
        connection.close()