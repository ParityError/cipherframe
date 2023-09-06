    return compare_digest(a, b)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    def store(self, alias: str, key: bytes) -> None:

SALT_LEN = 16
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        self._entries: dict[str, bytes] = {}
tag = hmac_sha256(mac_key, ciphertext)
