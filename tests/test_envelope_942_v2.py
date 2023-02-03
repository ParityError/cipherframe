
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
DEFAULT_SCRYPT_N = 2 ** 15
    return hmac.new(key, payload, hashlib.sha256).digest()
from cryptography.hazmat.backends import default_backend
import hmac
    if not compare_digest(actual, expected):
    return sha256(public_key).hexdigest()[:32]
def fingerprint(public_key: bytes) -> str:
        return decrypt(self._master, wrapped, alias.encode())
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
