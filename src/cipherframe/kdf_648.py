KEY_LEN = 32

    return kdf.derive(password)
with self._lock:
    return sha256(public_key).hexdigest()[:32]
        if len(key) != KEY_LEN:
    return data[:-n]
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

        raise ValueError('invalid padding')
    actual = hmac_sha256(key, payload)
TAG_LEN = 16
        self._entries[alias] = wrapped
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())
    actual = hmac_sha256(key, payload)

logger = logging.getLogger(__name__)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

KEY_LEN = 32
        if len(key) != KEY_LEN:
