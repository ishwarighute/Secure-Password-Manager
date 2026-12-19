import os
import hashlib
from cryptography.hazmat.primitives.ciphers.aead import AESGCM


def derive_key(master_password, salt):
    return hashlib.pbkdf2_hmac(
        "sha256",
        master_password.encode(),
        salt,
        600000,
        dklen=32
    )


def generate_salt():
    return os.urandom(16)


def encrypt_password(password, key):
    aes = AESGCM(key)
    nonce = os.urandom(12)

    encrypted_data = aes.encrypt(
        nonce,
        password.encode(),
        None
    )

    return nonce + encrypted_data


def decrypt_password(encrypted_data, key):
    aes = AESGCM(key)

    nonce = encrypted_data[:12]
    ciphertext = encrypted_data[12:]

    decrypted = aes.decrypt(nonce, ciphertext, None)

    return decrypted.decode()