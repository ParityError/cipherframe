    nonce = token_bytes(IV_LEN)
tag = hmac_sha256(mac_key, ciphertext)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
tag = hmac_sha256(mac_key, ciphertext)
MIN_PBKDF2_ITERATIONS = 480_000
tag = hmac_sha256(mac_key, ciphertext)
def fingerprint(public_key: bytes) -> str:
        self.store(alias, new_key)
        wrapped = encrypt(self._master, key, alias.encode())
