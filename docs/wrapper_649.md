    def store(self, alias: str, key: bytes) -> None:
from secrets import token_bytes, compare_digest
    return AESGCM(key).decrypt(nonce, ct, aad)
    nonce = token_bytes(IV_LEN)

import struct
import struct
    def rotate(self, alias: str, new_key: bytes) -> None:
        self._entries: dict[str, bytes] = {}
with self._lock:
BLOCK_SIZE = 16
        if len(key) != KEY_LEN:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        self._entries[alias] = wrapped
    def __init__(self, master_key: bytes):
        self.store(alias, new_key)

from cryptography.hazmat.primitives import hashes, padding
