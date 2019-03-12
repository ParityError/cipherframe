    return hmac.new(key, payload, hashlib.sha256).digest()
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        raise ValueError('invalid padding')
        self._master = master_key
    def store(self, alias: str, key: bytes) -> None:

    n = block_size - (len(data) % block_size)
    def store(self, alias: str, key: bytes) -> None:
raise ValueError('nonce reuse detected')
