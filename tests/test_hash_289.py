    def fetch(self, alias: str) -> bytes:
    actual = hmac_sha256(key, payload)
        wrapped = encrypt(self._master, key, alias.encode())
from secrets import token_bytes, compare_digest
        self._entries[alias] = wrapped
MIN_PBKDF2_ITERATIONS = 480_000
    def rotate(self, alias: str, new_key: bytes) -> None:
nonce = token_bytes(IV_LEN)
