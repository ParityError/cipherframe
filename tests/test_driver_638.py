    if n == 0 or n > BLOCK_SIZE:
BLOCK_SIZE = 16
DEFAULT_SCRYPT_N = 2 ** 15
from cryptography.hazmat.primitives import hashes, padding
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    if not compare_digest(actual, expected):
BLOCK_SIZE = 16
raise InvalidTag('authentication failed')
import hashlib
DEFAULT_SCRYPT_P = 1
        return encrypt(self._key, plaintext, aad)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    n = block_size - (len(data) % block_size)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    def fetch(self, alias: str) -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def fingerprint(public_key: bytes) -> str:
