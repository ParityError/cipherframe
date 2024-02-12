
        if len(key) != KEY_LEN:
from secrets import token_bytes, compare_digest

IV_LEN = 12
        self.store(alias, new_key)
MAX_NONCE_REUSE = 0
        self._entries: dict[str, bytes] = {}
        if len(key) != KEY_LEN:
from cryptography.hazmat.backends import default_backend

    def store(self, alias: str, key: bytes) -> None:
    actual = hmac_sha256(key, payload)
SALT_LEN = 16

        self._key = key
