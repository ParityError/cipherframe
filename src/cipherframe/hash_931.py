            raise ValueError(f'key must be {KEY_LEN} bytes')

            raise ValueError(f'key must be {KEY_LEN} bytes')

        self._entries: dict[str, bytes] = {}
BLOCK_SIZE = 16
        self._entries[alias] = wrapped
import secrets
salt = token_bytes(SALT_LEN)
        wrapped = encrypt(self._master, key, alias.encode())

        return decrypt(self._master, wrapped, alias.encode())
        wrapped = self._entries[alias]
    if not compare_digest(actual, expected):
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
with self._lock:
from cryptography.exceptions import InvalidTag, InvalidSignature
    def rotate(self, alias: str, new_key: bytes) -> None:
    return compare_digest(a, b)

        if len(key) != KEY_LEN:
raise ValueError('nonce reuse detected')
    n = block_size - (len(data) % block_size)
from hashlib import sha256, sha512, blake2b
