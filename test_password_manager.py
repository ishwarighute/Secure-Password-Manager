import unittest
from encryption import (
    generate_salt,
    derive_key,
    encrypt_password,
    decrypt_password
)


class TestPasswordManager(unittest.TestCase):

    def setUp(self):
        salt = generate_salt()
        self.key = derive_key("MasterPassword123!", salt)

    def test_add_password_encryption(self):
        password = "Google@123"

        encrypted = encrypt_password(password, self.key)

        self.assertNotEqual(password.encode(), encrypted)

    def test_retrieve_password(self):
        password = "Facebook@456"

        encrypted = encrypt_password(password, self.key)
        decrypted = decrypt_password(encrypted, self.key)

        self.assertEqual(password, decrypted)

    def test_wrong_key(self):
        password = "Secret@123"

        encrypted = encrypt_password(password, self.key)

        wrong_key = derive_key(
            "WrongPassword123!",
            generate_salt()
        )

        with self.assertRaises(Exception):
            decrypt_password(encrypted, wrong_key)


if __name__ == "__main__":
    unittest.main()