from mysql.connector import Error
from database import get_connection


def search_book():
    print("\n--- Search Book ---")
    keyword = input("Enter title, author, or category: ").strip()
    if not keyword:
        print("Please enter a search term.")
        return

    connection = get_connection()
    if not connection:
        return
    cursor = connection.cursor()
    try:
        pattern = f"%{keyword}%"
        cursor.execute(
            """SELECT book_id, title, author, category,
                      total_quantity, available_quantity
               FROM books
               WHERE title LIKE %s OR author LIKE %s OR category LIKE %s
               ORDER BY title""",
            (pattern, pattern, pattern)
        )
        rows = cursor.fetchall()
        if not rows:
            print("No matching books found.")
            return
        print(f"{'ID':<5} {'TITLE':<30} {'AUTHOR':<22} {'CATEGORY':<16} {'TOTAL':>6} {'AVAILABLE':>10}")
        print("-" * 95)
        for book_id, title, author, category, total, available in rows:
            print(f"{book_id:<5} {title[:29]:<30} {author[:21]:<22} {(category or '-')[:15]:<16} {total:>6} {available:>10}")
    except Error as exc:
        print(f"Search failed: {exc}")
    finally:
        cursor.close()
        connection.close()
