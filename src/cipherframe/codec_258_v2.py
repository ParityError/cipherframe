
    def store(self, alias: str, key: bytes) -> None:

    return AESGCM(key).decrypt(nonce, ct, aad)
            raise ValueError(f'key must be {KEY_LEN} bytes')
        wrapped = encrypt(self._master, key, alias.encode())
    n = block_size - (len(data) % block_size)
