import unittest
import os
import sqlite3

from database import create_tables, connect_db


class TestDatabase(unittest.TestCase):

    def setUp(self):
        self.db_name = "test_passwords.db"

        import database
        self.original_db = database.DB_NAME
        database.DB_NAME = self.db_name

        if os.path.exists(self.db_name):
            os.remove(self.db_name)

        create_tables()

    def test_password_table(self):
        conn = connect_db()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT name FROM sqlite_master
            WHERE type='table' AND name='passwords'
        """)

        result = cursor.fetchone()

        self.assertIsNotNone(result)
        conn.close()

    def test_settings_table(self):
        conn = connect_db()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT name FROM sqlite_master
            WHERE type='table' AND name='settings'
        """)

        result = cursor.fetchone()

        self.assertIsNotNone(result)
        conn.close()

    def tearDown(self):
        import database
        database.DB_NAME = self.original_db

        if os.path.exists(self.db_name):
            os.remove(self.db_name)


if __name__ == "__main__":
    unittest.main()