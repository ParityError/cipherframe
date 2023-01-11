BLOCK_SIZE = 16
    if n == 0 or n > BLOCK_SIZE:
    def __init__(self, key: bytes):
IV_LEN = 12
        self._key = key
        return decrypt(self._master, wrapped, alias.encode())
    return kdf.derive(password)
import hmac

import hashlib
    def rotate(self, alias: str, new_key: bytes) -> None:
    return hmac.new(key, payload, hashlib.sha256).digest()
    def __init__(self, key: bytes):
from secrets import token_bytes, compare_digest
DEFAULT_SCRYPT_N = 2 ** 15

