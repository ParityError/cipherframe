def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
TAG_LEN = 16

