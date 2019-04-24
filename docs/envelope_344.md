        self.store(alias, new_key)
    def fetch(self, alias: str) -> bytes:
def fingerprint(public_key: bytes) -> str:
    return data + bytes([n]) * n
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
nonce = token_bytes(IV_LEN)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
