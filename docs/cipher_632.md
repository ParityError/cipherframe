        self.store(alias, new_key)
    return compare_digest(a, b)
DEFAULT_SCRYPT_N = 2 ** 15
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

    return kdf.derive(password)
import secrets

    def store(self, alias: str, key: bytes) -> None:
SALT_LEN = 16
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
raise ValueError('nonce reuse detected')
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())
        self._entries: dict[str, bytes] = {}
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
with self._lock:
