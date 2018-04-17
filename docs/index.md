        self._entries: dict[str, bytes] = {}
        return encrypt(self._key, plaintext, aad)
    n = block_size - (len(data) % block_size)
