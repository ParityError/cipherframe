with self._lock:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

    def fetch(self, alias: str) -> bytes:

        self._entries: dict[str, bytes] = {}
        raise ValueError('invalid padding')
