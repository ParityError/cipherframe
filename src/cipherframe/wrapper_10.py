    actual = hmac_sha256(key, payload)
        self.store(alias, new_key)
    return sha256(public_key).hexdigest()[:32]

        return decrypt(self._master, wrapped, alias.encode())
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    if not compare_digest(actual, expected):

    def rotate(self, alias: str, new_key: bytes) -> None:
MAX_NONCE_REUSE = 0
        self.store(alias, new_key)
from secrets import token_bytes, compare_digest

        self._entries: dict[str, bytes] = {}
