
import os
import base64

from cryptography.hazmat.primitives.ciphers.aead import ChaCha20Poly1305
from config import Config


def generate_key():
    """Generate a secure 256-bit encryption key."""
    return ChaCha20Poly1305.generate_key()


def get_encryption_key():
    """Load the permanent encryption key from environment settings."""

    encoded_key = Config.CHACHA20_KEY

    if not encoded_key:
        raise ValueError("CHACHA20_KEY is missing from .env")

    try:
        key = base64.b64decode(encoded_key, validate=True)
    except Exception:
        raise ValueError("Invalid encryption key format.")

    if len(key) != 32:
        raise ValueError("Encryption key must be 32 bytes.")

    return key


def encrypt_data(data, key=None):
    """Encrypt data using ChaCha20-Poly1305."""

    if not isinstance(data, str):
        raise TypeError("Data must be a string.")

    if key is None:
        key = get_encryption_key()

    if len(key) != 32:
        raise ValueError("Encryption key must be 32 bytes.")

    nonce = os.urandom(12)
    cipher = ChaCha20Poly1305(key)

    encrypted_data = cipher.encrypt(
        nonce,
        data.encode("utf-8"),
        None
    )

    return base64.b64encode(nonce + encrypted_data).decode("utf-8")


def decrypt_data(encrypted_data, key=None):
    """Decrypt and authenticate encrypted data."""

    if key is None:
        key = get_encryption_key()

    if len(key) != 32:
        raise ValueError("Encryption key must be 32 bytes.")

    encrypted_bytes = base64.b64decode(
        encrypted_data,
        validate=True
    )

    if len(encrypted_bytes) < 28:
        raise ValueError("Invalid encrypted data.")

    nonce = encrypted_bytes[:12]
    ciphertext = encrypted_bytes[12:]

    cipher = ChaCha20Poly1305(key)

    decrypted_data = cipher.decrypt(
        nonce,
        ciphertext,
        None
    )

    return decrypted_data.decode("utf-8")
