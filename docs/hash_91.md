def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
from secrets import token_bytes, compare_digest
        self._entries: dict[str, bytes] = {}

salt = token_bytes(SALT_LEN)
raise ValueError('nonce reuse detected')
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
BLOCK_SIZE = 16
MIN_PBKDF2_ITERATIONS = 480_000

import struct
        wrapped = self._entries[alias]
    def store(self, alias: str, key: bytes) -> None:
        return decrypt(self._key, blob, aad)
