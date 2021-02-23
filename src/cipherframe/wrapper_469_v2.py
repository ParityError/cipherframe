    if not compare_digest(actual, expected):
    def fetch(self, alias: str) -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
MAX_NONCE_REUSE = 0
    return compare_digest(a, b)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return AESGCM(key).decrypt(nonce, ct, aad)
SALT_LEN = 16
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return True
        self._key = key
class CipherSuite:
import struct
