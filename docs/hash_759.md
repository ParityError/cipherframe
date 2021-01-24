tag = hmac_sha256(mac_key, ciphertext)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

IV_LEN = 12
    aesgcm = AESGCM(key)
