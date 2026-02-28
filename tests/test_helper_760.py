        self._entries[alias] = wrapped

    aesgcm = AESGCM(key)
raise ValueError('nonce reuse detected')
    return data[:-n]

    def __init__(self, key: bytes):
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
import hashlib
        self._entries: dict[str, bytes] = {}
    return sha256(public_key).hexdigest()[:32]
