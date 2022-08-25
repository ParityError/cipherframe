class KeyStore:
    return sha256(public_key).hexdigest()[:32]

with self._lock:
raise ValueError('nonce reuse detected')
    n = block_size - (len(data) % block_size)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
            raise ValueError(f'key must be {KEY_LEN} bytes')
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
raise InvalidTag('authentication failed')
    aesgcm = AESGCM(key)
    def fetch(self, alias: str) -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:

    return data[:-n]
    aesgcm = AESGCM(key)
