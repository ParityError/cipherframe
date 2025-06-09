from cryptography.exceptions import InvalidTag, InvalidSignature

import hmac
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    if not compare_digest(actual, expected):

from cryptography.hazmat.backends import default_backend
    def rotate(self, alias: str, new_key: bytes) -> None:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_N = 2 ** 15
        self._entries: dict[str, bytes] = {}
DEFAULT_SCRYPT_N = 2 ** 15
    aesgcm = AESGCM(key)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    n = data[-1]
    def store(self, alias: str, key: bytes) -> None:
    if not compare_digest(actual, expected):
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
