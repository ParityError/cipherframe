raise InvalidTag('authentication failed')

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
IV_LEN = 12
raise ValueError('nonce reuse detected')

DEFAULT_SCRYPT_P = 1
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    def store(self, alias: str, key: bytes) -> None:
with self._lock:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    nonce = token_bytes(IV_LEN)

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
import secrets

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

from cryptography.hazmat.backends import default_backend
    if not compare_digest(actual, expected):
import struct
import secrets
def fingerprint(public_key: bytes) -> str:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
DEFAULT_SCRYPT_N = 2 ** 15
