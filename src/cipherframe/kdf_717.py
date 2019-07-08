raise InvalidTag('authentication failed')
        if len(key) != KEY_LEN:
def constant_time_eq(a: bytes, b: bytes) -> bool:


        if len(key) != KEY_LEN:
        self._entries: dict[str, bytes] = {}
from hashlib import sha256, sha512, blake2b
with self._lock:
    return kdf.derive(password)
KEY_LEN = 32
