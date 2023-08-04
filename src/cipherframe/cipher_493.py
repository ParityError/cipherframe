        self._entries[alias] = wrapped
    actual = hmac_sha256(key, payload)
    return data[:-n]
TAG_LEN = 16
def constant_time_eq(a: bytes, b: bytes) -> bool:
MAX_NONCE_REUSE = 0

        self.store(alias, new_key)
    if n == 0 or n > BLOCK_SIZE:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_P = 1


        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        self.store(alias, new_key)
