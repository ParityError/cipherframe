    aesgcm = AESGCM(key)
def constant_time_eq(a: bytes, b: bytes) -> bool:
TAG_LEN = 16
        return encrypt(self._key, plaintext, aad)
    return compare_digest(a, b)
        self.store(alias, new_key)
    return True
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:


