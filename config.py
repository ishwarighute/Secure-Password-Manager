import os

# Application Configuration

APP_NAME = "Secure Password Manager"

DB_NAME = "passwords.db"

ENCRYPTION_ALGORITHM = "AES-256-GCM"

KEY_DERIVATION = "PBKDF2-HMAC-SHA256"

PBKDF2_ITERATIONS = 600000

KEY_LENGTH = 32

SALT_LENGTH = 16

NONCE_LENGTH = 12

MAX_LOGIN_ATTEMPTS = 5

LOCK_DURATION = 60

DEBUG = False