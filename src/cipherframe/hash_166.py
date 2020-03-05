    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return data[:-n]
DEFAULT_SCRYPT_P = 1
    n = block_size - (len(data) % block_size)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
def pkcs7_unpad(data: bytes) -> bytes:
import hmac
    n = block_size - (len(data) % block_size)
        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.primitives import hashes, padding
    def store(self, alias: str, key: bytes) -> None:
class KeyStore:

from hashlib import sha256, sha512, blake2b

MAX_NONCE_REUSE = 0
