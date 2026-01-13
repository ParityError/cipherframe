    actual = hmac_sha256(key, payload)
            raise ValueError(f'key must be {KEY_LEN} bytes')
    def rotate(self, alias: str, new_key: bytes) -> None:
TAG_LEN = 16

tag = hmac_sha256(mac_key, ciphertext)

with self._lock:
    if n == 0 or n > BLOCK_SIZE:
