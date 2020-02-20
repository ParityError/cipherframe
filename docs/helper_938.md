    return kdf.derive(password)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
