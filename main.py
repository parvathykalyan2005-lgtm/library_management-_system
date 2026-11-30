from database import test_connection
from book_management import (
    add_book, view_all_books, update_book, delete_book
)
from member_management import (
    register_member, view_members, update_member, delete_member
)
from issue_return import issue_book, return_book, view_issued_books
from search import search_book
from reports import library_reports


def display_menu():
    while True:
        print("\n" + "=" * 48)
        print("          LIBRARY MANAGEMENT SYSTEM")
        print("=" * 48)
        print("1.  Add Book")
        print("2.  View All Books")
        print("3.  Search Book")
        print("4.  Update Book")
        print("5.  Delete Book")
        print()
        print("6.  Register Member")
        print("7.  View Members")
        print("8.  Update Member")
        print("9.  Delete Member")
        print()
        print("10. Issue Book")
        print("11. Return Book")
        print("12. View Issued Books")
        print("13. Library Reports")
        print()
        print("0.  Exit")
        print("=" * 48)

        choice = input("Enter your choice: ").strip()

        actions = {
            "1": add_book,
            "2": view_all_books,
            "3": search_book,
            "4": update_book,
            "5": delete_book,
            "6": register_member,
            "7": view_members,
            "8": update_member,
            "9": delete_member,
            "10": issue_book,
            "11": return_book,
            "12": view_issued_books,
            "13": library_reports,
        }

        if choice == "0":
            print("Thank you for using the Library Management System!")
            break
        elif choice in actions:
            actions[choice]()
        else:
            print("Invalid choice. Please select a number from 0 to 13.")


if __name__ == "__main__":

    print("Checking database connection...")

    if not test_connection():

        print("Database connection failed!")
        print("Please check your MySQL settings.")

    else:

        print("Starting Library Management System...")
        display_menu()