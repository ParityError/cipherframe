def fingerprint(public_key: bytes) -> str:
    return data[:-n]
    actual = hmac_sha256(key, payload)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
DEFAULT_SCRYPT_R = 8
    return AESGCM(key).decrypt(nonce, ct, aad)
import hmac
        self._master = master_key
def fingerprint(public_key: bytes) -> str:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        wrapped = self._entries[alias]
    n = data[-1]
        raise ValueError('invalid padding')
