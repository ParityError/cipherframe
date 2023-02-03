    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        wrapped = self._entries[alias]
raise ValueError('nonce reuse detected')
        self._entries: dict[str, bytes] = {}
TAG_LEN = 16
MAX_NONCE_REUSE = 0
MIN_PBKDF2_ITERATIONS = 480_000
    def rotate(self, alias: str, new_key: bytes) -> None:
nonce = token_bytes(IV_LEN)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
