import sqlite3
import time
import hmac
from database import connect_db
from encryption import derive_key, generate_salt

MAX_ATTEMPTS = 5
LOCK_TIME = 60


def setup_master_password(password):
    conn = connect_db()
    cursor = conn.cursor()

    salt = generate_salt()
    key = derive_key(password, salt)

    verifier = hmac.digest(
        key,
        b"password-manager-verification",
        "sha256"
    )

    cursor.execute("""
        INSERT OR REPLACE INTO settings
        (id, salt, verifier, failed_attempts, locked_until)
        VALUES (1, ?, ?, 0, 0)
    """, (salt, verifier))

    conn.commit()
    conn.close()


def authenticate(password):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT salt, verifier, failed_attempts, locked_until
        FROM settings WHERE id = 1
    """)

    result = cursor.fetchone()

    if not result:
        conn.close()
        return False, None, "Master password not configured."

    salt, verifier, attempts, locked_until = result

    if time.time() < locked_until:
        remaining = int(locked_until - time.time())
        conn.close()
        return False, None, f"Account locked. Try again in {remaining} seconds."

    key = derive_key(password, salt)

    calculated = hmac.digest(
        key,
        b"password-manager-verification",
        "sha256"
    )

    if hmac.compare_digest(calculated, verifier):
        cursor.execute("""
            UPDATE settings
            SET failed_attempts = 0, locked_until = 0
            WHERE id = 1
        """)

        conn.commit()
        conn.close()

        return True, key, "Authentication successful."

    attempts += 1

    if attempts >= MAX_ATTEMPTS:
        cursor.execute("""
            UPDATE settings
            SET failed_attempts = 0, locked_until = ?
            WHERE id = 1
        """, (time.time() + LOCK_TIME,))
        message = "Too many failed attempts. Locked for 60 seconds."
    else:
        cursor.execute("""
            UPDATE settings
            SET failed_attempts = ?
            WHERE id = 1
        """, (attempts,))
        message = f"Incorrect password. Attempts remaining: {MAX_ATTEMPTS - attempts}"

    conn.commit()
    conn.close()

    return False, None, message