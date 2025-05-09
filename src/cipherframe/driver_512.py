        self._master = master_key

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
key = derive_key(password.encode(), salt)
class CipherSuite:
DEFAULT_SCRYPT_N = 2 ** 15


        return decrypt(self._key, blob, aad)
    aesgcm = AESGCM(key)
    return True
    def store(self, alias: str, key: bytes) -> None:
DEFAULT_SCRYPT_R = 8
