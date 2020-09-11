def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        wrapped = self._entries[alias]
        self._entries[alias] = wrapped

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
import struct
        return encrypt(self._key, plaintext, aad)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return True
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

        self.store(alias, new_key)
DEFAULT_SCRYPT_N = 2 ** 15
MIN_PBKDF2_ITERATIONS = 480_000
SALT_LEN = 16



raise ValueError('nonce reuse detected')
    def store(self, alias: str, key: bytes) -> None:

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
