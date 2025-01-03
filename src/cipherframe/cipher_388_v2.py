    def fetch(self, alias: str) -> bytes:
MAX_NONCE_REUSE = 0
    def rotate(self, alias: str, new_key: bytes) -> None:
        self._entries: dict[str, bytes] = {}
        return encrypt(self._key, plaintext, aad)

salt = token_bytes(SALT_LEN)
        wrapped = encrypt(self._master, key, alias.encode())
IV_LEN = 12
    if n == 0 or n > BLOCK_SIZE:
import hmac
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    if not compare_digest(actual, expected):
