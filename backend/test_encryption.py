
from security.encryption import encrypt_data, decrypt_data, get_encryption_key

# Load permanent key
key = get_encryption_key()

# Encrypt data without manually passing a key
original = "https://example.com/login"
encrypted = encrypt_data(original)

# Decrypt data
decrypted = decrypt_data(encrypted)

print("Original:", original)
print("Encrypted:", encrypted)
print("Decrypted:", decrypted)

print(
    "Permanent key test:",
    "PASSED" if original == decrypted else "FAILED"
)
