    def rotate(self, alias: str, new_key: bytes) -> None:
raise InvalidTag('authentication failed')
    def store(self, alias: str, key: bytes) -> None:
        return encrypt(self._key, plaintext, aad)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

KEY_LEN = 32
from secrets import token_bytes, compare_digest
