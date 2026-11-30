from mysql.connector import Error
from database import get_connection
from utils import read_int, today


def issue_book():
    print("\n--- Issue Book ---")
    book_id = read_int("Book ID: ", minimum=1)
    member_id = read_int("Member ID: ", minimum=1)

    connection = get_connection()
    if not connection:
        return
    cursor = connection.cursor()
    try:
        connection.start_transaction()

        cursor.execute(
            "SELECT available_quantity FROM books WHERE book_id=%s FOR UPDATE",
            (book_id,)
        )
        book = cursor.fetchone()
        if not book:
            print("Book ID not found.")
            connection.rollback()
            return
        if book[0] <= 0:
            print("No copies of this book are currently available.")
            connection.rollback()
            return

        cursor.execute("SELECT member_id FROM members WHERE member_id=%s", (member_id,))
        if not cursor.fetchone():
            print("Member ID not found. Register the member first.")
            connection.rollback()
            return

        cursor.execute(
            """INSERT INTO issued_books
               (book_id, member_id, issue_date, status)
               VALUES (%s, %s, %s, 'Issued')""",
            (book_id, member_id, today())
        )
        cursor.execute(
            "UPDATE books SET available_quantity=available_quantity-1 WHERE book_id=%s",
            (book_id,)
        )
        connection.commit()
        print(f"Book issued successfully. Issue ID: {cursor.lastrowid}")
    except Error as exc:
        connection.rollback()
        print(f"Could not issue book: {exc}")
    finally:
        cursor.close()
        connection.close()


def return_book():
    print("\n--- Return Book ---")
    issue_id = read_int("Enter issue ID: ", minimum=1)

    connection = get_connection()
    if not connection:
        return
    cursor = connection.cursor()
    try:
        connection.start_transaction()
        cursor.execute(
            "SELECT book_id, status FROM issued_books WHERE issue_id=%s FOR UPDATE",
            (issue_id,)
        )
        record = cursor.fetchone()
        if not record:
            print("Issue ID not found.")
            connection.rollback()
            return
        book_id, status = record
        if status == "Returned":
            print("This book has already been returned.")
            connection.rollback()
            return

        cursor.execute(
            """UPDATE issued_books
               SET status='Returned', return_date=%s
               WHERE issue_id=%s""",
            (today(), issue_id)
        )
        cursor.execute(
            """UPDATE books SET available_quantity=available_quantity+1
               WHERE book_id=%s""",
            (book_id,)
        )
        connection.commit()
        print("Book returned successfully.")
    except Error as exc:
        connection.rollback()
        print(f"Could not return book: {exc}")
    finally:
        cursor.close()
        connection.close()


def view_issued_books():
    print("\n--- Issued Books ---")
    connection = get_connection()
    if not connection:
        return
    cursor = connection.cursor()
    try:
        cursor.execute(
            """SELECT i.issue_id, b.title, m.name, i.issue_date,
                      i.return_date, i.status
               FROM issued_books i
               JOIN books b ON i.book_id=b.book_id
               JOIN members m ON i.member_id=m.member_id
               ORDER BY i.issue_id DESC"""
        )
        rows = cursor.fetchall()
        if not rows:
            print("No issue records found.")
            return
        print(f"{'ISSUE ID':<9} {'BOOK':<27} {'MEMBER':<22} {'ISSUE DATE':<12} {'RETURN DATE':<12} {'STATUS'}")
        print("-" * 100)
        for issue_id, title, name, issue_date, return_date, status in rows:
            print(f"{issue_id:<9} {title[:26]:<27} {name[:21]:<22} {str(issue_date):<12} {str(return_date or '-'):<12} {status}")
    except Error as exc:
        print(f"Could not retrieve issue records: {exc}")
    finally:
        cursor.close()
        connection.close()
