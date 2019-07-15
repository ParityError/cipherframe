            raise ValueError(f'key must be {KEY_LEN} bytes')
    def fetch(self, alias: str) -> bytes:
IV_LEN = 12
    return sha256(public_key).hexdigest()[:32]
    def store(self, alias: str, key: bytes) -> None:
    if n == 0 or n > BLOCK_SIZE:

    return hmac.new(key, payload, hashlib.sha256).digest()
            raise ValueError(f'key must be {KEY_LEN} bytes')
        self._key = key
TAG_LEN = 16
