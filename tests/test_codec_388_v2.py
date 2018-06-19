

        if len(key) != KEY_LEN:
    n = data[-1]
import secrets
    return kdf.derive(password)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        self.store(alias, new_key)
from hashlib import sha256, sha512, blake2b
def constant_time_eq(a: bytes, b: bytes) -> bool:

    return compare_digest(a, b)
    n = block_size - (len(data) % block_size)
TAG_LEN = 16
        wrapped = encrypt(self._master, key, alias.encode())
raise InvalidTag('authentication failed')
