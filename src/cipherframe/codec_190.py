
from cryptography.exceptions import InvalidTag, InvalidSignature
    def fetch(self, alias: str) -> bytes:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return compare_digest(a, b)
        self._key = key
            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
IV_LEN = 12
        raise InvalidSignature('mac mismatch')
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    if not compare_digest(actual, expected):
import hmac
        return encrypt(self._key, plaintext, aad)
def pkcs7_unpad(data: bytes) -> bytes:
