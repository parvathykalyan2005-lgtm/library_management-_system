from mysql.connector import Error, IntegrityError
from database import get_connection
from utils import read_non_empty, read_int, pause


def add_book():
    print("\n--- Add Book ---")
    title = read_non_empty("Book title: ")
    author = read_non_empty("Author: ")
    category = input("Category: ").strip()
    quantity = read_int("Total quantity: ", minimum=1)

    connection = get_connection()
    if not connection:
        return
    try:
        cursor = connection.cursor()
        cursor.execute(
            """INSERT INTO books
               (title, author, category, total_quantity, available_quantity)
               VALUES (%s, %s, %s, %s, %s)""",
            (title, author, category or None, quantity, quantity)
        )
        connection.commit()
        print(f"Book added successfully. Book ID: {cursor.lastrowid}")
    except Error as exc:
        connection.rollback()
        print(f"Could not add book: {exc}")
    finally:
        cursor.close()
        connection.close()


def view_all_books():
    print("\n--- All Books ---")
    connection = get_connection()
    if not connection:
        return
    cursor = connection.cursor()
    try:
        cursor.execute(
            """SELECT book_id, title, author, category,
                      total_quantity, available_quantity
               FROM books ORDER BY book_id"""
        )
        rows = cursor.fetchall()
        if not rows:
            print("No books found.")
            return
        print(f"{'ID':<5} {'TITLE':<28} {'AUTHOR':<20} {'CATEGORY':<16} {'TOTAL':>6} {'AVAILABLE':>10}")
        print("-" * 92)
        for row in rows:
            book_id, title, author, category, total, available = row
            print(f"{book_id:<5} {title[:27]:<28} {author[:19]:<20} {(category or '-')[:15]:<16} {total:>6} {available:>10}")
    except Error as exc:
        print(f"Could not retrieve books: {exc}")
    finally:
        cursor.close()
        connection.close()


def update_book():
    print("\n--- Update Book ---")
    book_id = read_int("Enter book ID: ", minimum=1)
    connection = get_connection()
    if not connection:
        return
    cursor = connection.cursor()
    try:
        cursor.execute(
            "SELECT title, author, category, total_quantity, available_quantity FROM books WHERE book_id=%s",
            (book_id,)
        )
        row = cursor.fetchone()
        if not row:
            print("Book ID not found.")
            return

        title, author, category, total, available = row
        issued_count = total - available
        print("Press Enter to keep the current value.")
        new_title = input(f"Title [{title}]: ").strip() or title
        new_author = input(f"Author [{author}]: ").strip() or author
        new_category = input(f"Category [{category or ''}]: ").strip()
        if not new_category:
            new_category = category

        raw_total = input(f"Total quantity [{total}]: ").strip()
        new_total = total if not raw_total else int(raw_total)
        if new_total < issued_count:
            print(f"Cannot set total below {issued_count}; that many copies are currently issued.")
            return
        if new_total < 0:
            print("Quantity cannot be negative.")
            return

        new_available = new_total - issued_count
        cursor.execute(
            """UPDATE books
               SET title=%s, author=%s, category=%s,
                   total_quantity=%s, available_quantity=%s
               WHERE book_id=%s""",
            (new_title, new_author, new_category, new_total, new_available, book_id)
        )
        connection.commit()
        print("Book updated successfully.")
    except ValueError:
        connection.rollback()
        print("Quantity must be a whole number.")
    except Error as exc:
        connection.rollback()
        print(f"Could not update book: {exc}")
    finally:
        cursor.close()
        connection.close()


def delete_book():
    print("\n--- Delete Book ---")
    book_id = read_int("Enter book ID to delete: ", minimum=1)
    confirm = input("Are you sure? (y/n): ").strip().lower()
    if confirm != "y":
        print("Delete cancelled.")
        return

    connection = get_connection()
    if not connection:
        return
    cursor = connection.cursor()
    try:
        cursor.execute("DELETE FROM books WHERE book_id=%s", (book_id,))
        connection.commit()
        if cursor.rowcount:
            print("Book deleted successfully.")
        else:
            print("Book ID not found.")
    except IntegrityError:
        connection.rollback()
        print("This book has issue history and cannot be deleted. Keep it for library records.")
    except Error as exc:
        connection.rollback()
        print(f"Could not delete book: {exc}")
    finally:
        cursor.close()
        connection.close()
