
MIN_PBKDF2_ITERATIONS = 480_000
    def store(self, alias: str, key: bytes) -> None:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
raise ValueError('nonce reuse detected')
    return sha256(public_key).hexdigest()[:32]
