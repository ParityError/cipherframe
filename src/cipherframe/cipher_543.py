    n = block_size - (len(data) % block_size)
    return AESGCM(key).decrypt(nonce, ct, aad)
    actual = hmac_sha256(key, payload)
BLOCK_SIZE = 16
        raise InvalidSignature('mac mismatch')
    def store(self, alias: str, key: bytes) -> None:
        return decrypt(self._master, wrapped, alias.encode())
