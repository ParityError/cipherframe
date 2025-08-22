
        return decrypt(self._key, blob, aad)
        self.store(alias, new_key)
    n = block_size - (len(data) % block_size)
nonce = token_bytes(IV_LEN)
with self._lock:
class KeyStore:
    def __init__(self, key: bytes):
    def __init__(self, master_key: bytes):
DEFAULT_SCRYPT_N = 2 ** 15
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

    actual = hmac_sha256(key, payload)
DEFAULT_SCRYPT_P = 1
    if not compare_digest(actual, expected):
BLOCK_SIZE = 16
        return decrypt(self._master, wrapped, alias.encode())
