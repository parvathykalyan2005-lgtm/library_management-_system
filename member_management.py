from mysql.connector import Error, IntegrityError
from database import get_connection
from utils import read_non_empty, read_int, today


def register_member():
    print("\n--- Register Member ---")
    name = read_non_empty("Member name: ")
    email = input("Email (optional): ").strip() or None
    phone = input("Phone (optional): ").strip() or None

    connection = get_connection()
    if not connection:
        return
    cursor = connection.cursor()
    try:
        cursor.execute(
            "INSERT INTO members (name, email, phone, join_date) VALUES (%s, %s, %s, %s)",
            (name, email, phone, today())
        )
        connection.commit()
        print(f"Member registered. Member ID: {cursor.lastrowid}")
    except IntegrityError:
        connection.rollback()
        print("That email address is already registered.")
    except Error as exc:
        connection.rollback()
        print(f"Could not register member: {exc}")
    finally:
        cursor.close()
        connection.close()


def view_members():
    print("\n--- Library Members ---")
    connection = get_connection()
    if not connection:
        return
    cursor = connection.cursor()
    try:
        cursor.execute(
            "SELECT member_id, name, email, phone, join_date FROM members ORDER BY member_id"
        )
        rows = cursor.fetchall()
        if not rows:
            print("No members registered.")
            return
        print(f"{'ID':<5} {'NAME':<25} {'EMAIL':<30} {'PHONE':<16} {'JOIN DATE'}")
        print("-" * 90)
        for member_id, name, email, phone, join_date in rows:
            print(f"{member_id:<5} {name[:24]:<25} {(email or '-')[:29]:<30} {(phone or '-')[:16]:<16} {join_date}")
    except Error as exc:
        print(f"Could not retrieve members: {exc}")
    finally:
        cursor.close()
        connection.close()


def update_member():
    print("\n--- Update Member ---")
    member_id = read_int("Enter member ID: ", minimum=1)
    connection = get_connection()
    if not connection:
        return
    cursor = connection.cursor()
    try:
        cursor.execute(
            "SELECT name, email, phone FROM members WHERE member_id=%s",
            (member_id,)
        )
        row = cursor.fetchone()
        if not row:
            print("Member ID not found.")
            return
        name, email, phone = row
        print("Press Enter to keep the current value. Enter '-' to clear email or phone.")
        new_name = input(f"Name [{name}]: ").strip() or name
        raw_email = input(f"Email [{email or ''}]: ").strip()
        raw_phone = input(f"Phone [{phone or ''}]: ").strip()
        new_email = None if raw_email == "-" else (raw_email or email)
        new_phone = None if raw_phone == "-" else (raw_phone or phone)

        cursor.execute(
            "UPDATE members SET name=%s, email=%s, phone=%s WHERE member_id=%s",
            (new_name, new_email, new_phone, member_id)
        )
        connection.commit()
        print("Member updated successfully.")
    except IntegrityError:
        connection.rollback()
        print("That email address belongs to another member.")
    except Error as exc:
        connection.rollback()
        print(f"Could not update member: {exc}")
    finally:
        cursor.close()
        connection.close()


def delete_member():
    print("\n--- Delete Member ---")
    member_id = read_int("Enter member ID to delete: ", minimum=1)
    if input("Are you sure? (y/n): ").strip().lower() != "y":
        print("Delete cancelled.")
        return

    connection = get_connection()
    if not connection:
        return
    cursor = connection.cursor()
    try:
        cursor.execute("DELETE FROM members WHERE member_id=%s", (member_id,))
        connection.commit()
        if cursor.rowcount:
            print("Member deleted successfully.")
        else:
            print("Member ID not found.")
    except IntegrityError:
        connection.rollback()
        print("This member has issue history and cannot be deleted. Keep the member record for library records.")
    except Error as exc:
        connection.rollback()
        print(f"Could not delete member: {exc}")
    finally:
        cursor.close()
        connection.close()
