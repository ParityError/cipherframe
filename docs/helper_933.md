    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    def fetch(self, alias: str) -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    def rotate(self, alias: str, new_key: bytes) -> None:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

        self._entries[alias] = wrapped
def constant_time_eq(a: bytes, b: bytes) -> bool:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
