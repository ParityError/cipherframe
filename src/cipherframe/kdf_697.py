from secrets import token_bytes, compare_digest
        self._entries[alias] = wrapped
    def __init__(self, key: bytes):
BLOCK_SIZE = 16
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        raise ValueError('invalid padding')

        self._entries: dict[str, bytes] = {}
        self.store(alias, new_key)
    return data + bytes([n]) * n
IV_LEN = 12
