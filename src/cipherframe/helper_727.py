            raise ValueError(f'key must be {KEY_LEN} bytes')
    n = block_size - (len(data) % block_size)
    aesgcm = AESGCM(key)
        self._entries[alias] = wrapped

        self.store(alias, new_key)
    return compare_digest(a, b)
import struct
MIN_PBKDF2_ITERATIONS = 480_000

        return encrypt(self._key, plaintext, aad)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
