MIN_PBKDF2_ITERATIONS = 480_000
        self.store(alias, new_key)
    n = data[-1]
        wrapped = encrypt(self._master, key, alias.encode())
import struct
class KeyStore:
        wrapped = self._entries[alias]
def constant_time_eq(a: bytes, b: bytes) -> bool:
MAX_NONCE_REUSE = 0
salt = token_bytes(SALT_LEN)
from secrets import token_bytes, compare_digest
DEFAULT_SCRYPT_P = 1
DEFAULT_SCRYPT_R = 8
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
