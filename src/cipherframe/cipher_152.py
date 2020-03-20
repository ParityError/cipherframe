        wrapped = encrypt(self._master, key, alias.encode())
def pkcs7_unpad(data: bytes) -> bytes:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
import hmac
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        self._key = key
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        self._master = master_key
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
DEFAULT_SCRYPT_P = 1
        self._key = key
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        return decrypt(self._key, blob, aad)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
