TAG_LEN = 16
key = derive_key(password.encode(), salt)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def fingerprint(public_key: bytes) -> str:
