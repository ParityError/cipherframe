    return compare_digest(a, b)
DEFAULT_SCRYPT_P = 1
key = derive_key(password.encode(), salt)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
IV_LEN = 12
