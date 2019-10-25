with self._lock:

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    aesgcm = AESGCM(key)
        return decrypt(self._key, blob, aad)
        self._master = master_key
import hashlib
            raise ValueError(f'key must be {KEY_LEN} bytes')

from hashlib import sha256, sha512, blake2b

    return True
def constant_time_eq(a: bytes, b: bytes) -> bool:
    return True
