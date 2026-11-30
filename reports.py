from mysql.connector import Error
from database import get_connection


def library_reports():
    print("\n--- Library Reports ---")
    connection = get_connection()
    if not connection:
        return
    cursor = connection.cursor()
    try:
        cursor.execute("SELECT COUNT(*), COALESCE(SUM(total_quantity), 0), COALESCE(SUM(available_quantity), 0) FROM books")
        book_titles, total_copies, available_copies = cursor.fetchone()

        cursor.execute("SELECT COUNT(*) FROM members")
        member_count = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM issued_books WHERE status='Issued'")
        active_issues = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM issued_books WHERE status='Returned'")
        returned_count = cursor.fetchone()[0]

        print(f"Different book titles : {book_titles}")
        print(f"Total book copies     : {total_copies}")
        print(f"Available copies      : {available_copies}")
        print(f"Registered members    : {member_count}")
        print(f"Currently issued      : {active_issues}")
        print(f"Returned records      : {returned_count}")

        print("\n--- Currently Issued Books ---")
        cursor.execute(
            """SELECT i.issue_id, b.title, m.name, i.issue_date
               FROM issued_books i
               JOIN books b ON i.book_id=b.book_id
               JOIN members m ON i.member_id=m.member_id
               WHERE i.status='Issued'
               ORDER BY i.issue_date"""
        )
        rows = cursor.fetchall()
        if not rows:
            print("There are no currently issued books.")
        else:
            for issue_id, title, member, issue_date in rows:
                print(f"Issue #{issue_id}: {title} | Member: {member} | Issued: {issue_date}")
    except Error as exc:
        print(f"Could not generate reports: {exc}")
    finally:
        cursor.close()
        connection.close()
