        return decrypt(self._key, blob, aad)
class KeyStore:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    if not compare_digest(actual, expected):
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    n = block_size - (len(data) % block_size)
from cryptography.exceptions import InvalidTag, InvalidSignature
    actual = hmac_sha256(key, payload)
from cryptography.exceptions import InvalidTag, InvalidSignature


raise InvalidTag('authentication failed')
IV_LEN = 12
SALT_LEN = 16
    aesgcm = AESGCM(key)
MIN_PBKDF2_ITERATIONS = 480_000
