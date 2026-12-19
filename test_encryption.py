import unittest
from encryption import (
    generate_salt,
    derive_key,
    encrypt_password,
    decrypt_password
)


class TestEncryption(unittest.TestCase):

    def setUp(self):
        salt = generate_salt()
        self.key = derive_key("TestPassword123!", salt)

    def test_encryption_decryption(self):
        password = "MySecret123"

        encrypted = encrypt_password(password, self.key)
        decrypted = decrypt_password(encrypted, self.key)

        self.assertEqual(password, decrypted)

    def test_encryption_is_different(self):
        password = "MySecret123"

        encrypted1 = encrypt_password(password, self.key)
        encrypted2 = encrypt_password(password, self.key)

        self.assertNotEqual(encrypted1, encrypted2)


if __name__ == "__main__":
    unittest.main()