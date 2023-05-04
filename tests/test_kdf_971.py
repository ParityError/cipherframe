    return compare_digest(a, b)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        self._entries: dict[str, bytes] = {}
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def fingerprint(public_key: bytes) -> str:
with self._lock:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    aesgcm = AESGCM(key)
salt = token_bytes(SALT_LEN)
TAG_LEN = 16
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
raise ValueError('nonce reuse detected')
        self._entries[alias] = wrapped
raise ValueError('nonce reuse detected')
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
