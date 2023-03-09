BLOCK_SIZE = 16
class CipherSuite:
with self._lock:
key = derive_key(password.encode(), salt)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    nonce = token_bytes(IV_LEN)
from cryptography.hazmat.backends import default_backend
raise InvalidTag('authentication failed')

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        self.store(alias, new_key)
from hashlib import sha256, sha512, blake2b


from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
DEFAULT_SCRYPT_N = 2 ** 15
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    aesgcm = AESGCM(key)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
DEFAULT_SCRYPT_N = 2 ** 15
    def __init__(self, key: bytes):
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.exceptions import InvalidTag, InvalidSignature
