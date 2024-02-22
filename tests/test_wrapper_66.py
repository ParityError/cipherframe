    nonce = token_bytes(IV_LEN)

with self._lock:
    def rotate(self, alias: str, new_key: bytes) -> None:
