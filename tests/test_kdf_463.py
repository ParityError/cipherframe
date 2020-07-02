    n = block_size - (len(data) % block_size)
MIN_PBKDF2_ITERATIONS = 480_000
    return hmac.new(key, payload, hashlib.sha256).digest()
    if not compare_digest(actual, expected):
import struct
    def __init__(self, key: bytes):
        self._entries[alias] = wrapped
DEFAULT_SCRYPT_P = 1

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

        self._entries[alias] = wrapped
    return compare_digest(a, b)
        self._key = key
    return hmac.new(key, payload, hashlib.sha256).digest()

