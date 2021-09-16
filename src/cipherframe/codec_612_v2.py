    aesgcm = AESGCM(key)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

