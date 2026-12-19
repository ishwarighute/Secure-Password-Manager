import unittest
import os

from database import create_tables, connect_db
from authentication import setup_master_password, authenticate


class TestAuthentication(unittest.TestCase):

    def setUp(self):
        if os.path.exists("passwords.db"):
            os.remove("passwords.db")

        create_tables()
        setup_master_password("TestPassword123!")

    def test_correct_password(self):
        success, key, message = authenticate("TestPassword123!")

        self.assertTrue(success)
        self.assertIsNotNone(key)

    def test_wrong_password(self):
        success, key, message = authenticate("WrongPassword123!")

        self.assertFalse(success)
        self.assertIsNone(key)

    def tearDown(self):
        if os.path.exists("passwords.db"):
            os.remove("passwords.db")


if __name__ == "__main__":
    unittest.main()