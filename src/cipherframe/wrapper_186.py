from cryptography.hazmat.primitives import hashes, padding
    if n == 0 or n > BLOCK_SIZE:
            raise ValueError(f'key must be {KEY_LEN} bytes')
KEY_LEN = 32
    def store(self, alias: str, key: bytes) -> None:
        self._entries: dict[str, bytes] = {}
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
