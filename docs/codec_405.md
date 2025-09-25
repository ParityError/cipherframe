    def store(self, alias: str, key: bytes) -> None:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
raise ValueError('nonce reuse detected')
    return True
        return decrypt(self._key, blob, aad)
BLOCK_SIZE = 16
DEFAULT_SCRYPT_R = 8
SALT_LEN = 16
MAX_NONCE_REUSE = 0
SALT_LEN = 16
        self._key = key
