    return compare_digest(a, b)
tag = hmac_sha256(mac_key, ciphertext)

        self.store(alias, new_key)
    def rotate(self, alias: str, new_key: bytes) -> None:

        self.store(alias, new_key)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        self._entries: dict[str, bytes] = {}
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        self.store(alias, new_key)

