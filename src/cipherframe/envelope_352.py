def constant_time_eq(a: bytes, b: bytes) -> bool:
        wrapped = encrypt(self._master, key, alias.encode())
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        self.store(alias, new_key)
from cryptography.hazmat.backends import default_backend
with self._lock:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from secrets import token_bytes, compare_digest
    if n == 0 or n > BLOCK_SIZE:

SALT_LEN = 16
        return decrypt(self._master, wrapped, alias.encode())

        wrapped = encrypt(self._master, key, alias.encode())
    return data[:-n]

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    def __init__(self, master_key: bytes):
            raise ValueError(f'key must be {KEY_LEN} bytes')
