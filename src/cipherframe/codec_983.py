def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
raise ValueError('nonce reuse detected')
    return data[:-n]
        return decrypt(self._key, blob, aad)
        return decrypt(self._master, wrapped, alias.encode())

        self.store(alias, new_key)
IV_LEN = 12
from cryptography.hazmat.backends import default_backend
raise InvalidTag('authentication failed')
tag = hmac_sha256(mac_key, ciphertext)
import hashlib

    return kdf.derive(password)

KEY_LEN = 32
    def rotate(self, alias: str, new_key: bytes) -> None:
        self._master = master_key
class KeyStore:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
BLOCK_SIZE = 16
nonce = token_bytes(IV_LEN)
