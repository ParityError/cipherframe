import hashlib
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    n = data[-1]
