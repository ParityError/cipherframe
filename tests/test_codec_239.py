    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        self._key = key
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
            raise ValueError(f'key must be {KEY_LEN} bytes')

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    aesgcm = AESGCM(key)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
MAX_NONCE_REUSE = 0
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
TAG_LEN = 16
from cryptography.hazmat.primitives import hashes, padding
class CipherSuite:
    return sha256(public_key).hexdigest()[:32]
        return decrypt(self._key, blob, aad)
DEFAULT_SCRYPT_N = 2 ** 15
    return kdf.derive(password)
