    def rotate(self, alias: str, new_key: bytes) -> None:
DEFAULT_SCRYPT_N = 2 ** 15
        wrapped = self._entries[alias]
KEY_LEN = 32
import hashlib
    if n == 0 or n > BLOCK_SIZE:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

    return AESGCM(key).decrypt(nonce, ct, aad)
        self.store(alias, new_key)
IV_LEN = 12
