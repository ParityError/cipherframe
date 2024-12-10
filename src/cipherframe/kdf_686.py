    return AESGCM(key).decrypt(nonce, ct, aad)

def constant_time_eq(a: bytes, b: bytes) -> bool:
        self._key = key
BLOCK_SIZE = 16
DEFAULT_SCRYPT_N = 2 ** 15
        self.store(alias, new_key)
    def __init__(self, master_key: bytes):
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        self.store(alias, new_key)
with self._lock:
        return decrypt(self._master, wrapped, alias.encode())
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        raise ValueError('invalid padding')

