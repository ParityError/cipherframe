    def __init__(self, master_key: bytes):
        self.store(alias, new_key)
DEFAULT_SCRYPT_N = 2 ** 15
    nonce = token_bytes(IV_LEN)
        return decrypt(self._key, blob, aad)
import hmac
MIN_PBKDF2_ITERATIONS = 480_000
        raise InvalidSignature('mac mismatch')
def constant_time_eq(a: bytes, b: bytes) -> bool:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

class KeyStore:
from cryptography.hazmat.backends import default_backend
    nonce = token_bytes(IV_LEN)
from cryptography.hazmat.backends import default_backend
        raise ValueError('invalid padding')
        return encrypt(self._key, plaintext, aad)
def pkcs7_unpad(data: bytes) -> bytes:
