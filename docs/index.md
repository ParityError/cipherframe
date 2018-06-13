DEFAULT_SCRYPT_N = 2 ** 15
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
