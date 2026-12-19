import argparse
import getpass
import sqlite3
import sys

from database import connect_db, create_tables
from encryption import encrypt_password, decrypt_password
from authentication import setup_master_password, authenticate


def initialize():
    create_tables()

    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT id FROM settings WHERE id = 1")
    exists = cursor.fetchone()
    conn.close()

    if not exists:
        print("=== Secure Password Manager Setup ===")

        while True:
            password = getpass.getpass("Create master password: ")
            confirm = getpass.getpass("Confirm master password: ")

            if len(password) < 12:
                print("Password must contain at least 12 characters.")
            elif password != confirm:
                print("Passwords do not match.")
            else:
                setup_master_password(password)
                print("Master password created successfully.")
                break


def login():
    print("\n=== Master Password Login ===")

    password = getpass.getpass("Enter master password: ")

    success, key, message = authenticate(password)

    print(message)

    if not success:
        sys.exit(1)

    return key


def add_password(key, website, username):
    password = getpass.getpass("Enter website password: ")

    encrypted = encrypt_password(password, key)

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO passwords
        (website, username, encrypted_password)
        VALUES (?, ?, ?)
    """, (website, username, encrypted))

    conn.commit()
    conn.close()

    print("Password saved successfully!")


def list_passwords(key):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, website, username, encrypted_password
        FROM passwords
    """)

    records = cursor.fetchall()
    conn.close()

    if not records:
        print("No passwords found.")
        return

    for record in records:
        password = decrypt_password(record[3], key)

        print("\nID:", record[0])
        print("Website:", record[1])
        print("Username:", record[2])
        print("Password:", password)
        print("-" * 30)


def find_password(key, website):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, website, username, encrypted_password
        FROM passwords
        WHERE website LIKE ?
    """, ("%" + website + "%",))

    records = cursor.fetchall()
    conn.close()

    if not records:
        print("No matching password found.")
        return

    for record in records:
        password = decrypt_password(record[3], key)

        print("\nID:", record[0])
        print("Website:", record[1])
        print("Username:", record[2])
        print("Password:", password)


def delete_password(record_id):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM passwords WHERE id = ?",
        (record_id,)
    )

    conn.commit()

    if cursor.rowcount:
        print("Password deleted successfully.")
    else:
        print("Record not found.")

    conn.close()


def main():
    initialize()

    parser = argparse.ArgumentParser(
        description="Secure Password Manager"
    )

    subparsers = parser.add_subparsers(
        dest="action",
        required=True
    )

    add_parser = subparsers.add_parser("add")
    add_parser.add_argument("website")
    add_parser.add_argument("username")

    subparsers.add_parser("list")

    find_parser = subparsers.add_parser("find")
    find_parser.add_argument("website")

    delete_parser = subparsers.add_parser("delete")
    delete_parser.add_argument("id", type=int)

    args = parser.parse_args()

    key = login()

    try:
        if args.action == "add":
            add_password(key, args.website, args.username)

        elif args.action == "list":
            list_passwords(key)

        elif args.action == "find":
            find_password(key, args.website)

        elif args.action == "delete":
            delete_password(args.id)

    except Exception:
        print("Operation failed. Check your input or database.")


if __name__ == "__main__":
    main()