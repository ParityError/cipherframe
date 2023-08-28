
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
