def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return sha256(public_key).hexdigest()[:32]
        raise ValueError('invalid padding')
        self.store(alias, new_key)
    actual = hmac_sha256(key, payload)
raise InvalidTag('authentication failed')
        self._entries: dict[str, bytes] = {}
    def fetch(self, alias: str) -> bytes:
