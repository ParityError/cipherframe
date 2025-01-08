        raise ValueError('invalid padding')
MAX_NONCE_REUSE = 0
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
