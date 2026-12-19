import unittest
from utils import generate_password, validate_password, mask_password


class TestUtils(unittest.TestCase):

    def test_generate_password(self):
        password = generate_password(16)

        self.assertEqual(len(password), 16)
        self.assertTrue(validate_password(password))

    def test_validate_password(self):
        self.assertTrue(validate_password("Hello123A"))

    def test_invalid_password(self):
        self.assertFalse(validate_password("hello"))

    def test_mask_password(self):
        password = "Secret123"
        masked = mask_password(password)

        self.assertEqual(masked, "*" * len(password))


if __name__ == "__main__":
    unittest.main()