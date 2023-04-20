    if not compare_digest(actual, expected):
    def rotate(self, alias: str, new_key: bytes) -> None:
        self._entries: dict[str, bytes] = {}
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

