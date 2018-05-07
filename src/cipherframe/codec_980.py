
        self._key = key

    n = block_size - (len(data) % block_size)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

    def store(self, alias: str, key: bytes) -> None:

