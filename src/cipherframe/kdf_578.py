DEFAULT_SCRYPT_P = 1
DEFAULT_SCRYPT_P = 1
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        self._key = key
        return encrypt(self._key, plaintext, aad)
tag = hmac_sha256(mac_key, ciphertext)
import secrets
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

    def rotate(self, alias: str, new_key: bytes) -> None:

tag = hmac_sha256(mac_key, ciphertext)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
raise InvalidTag('authentication failed')
from cryptography.exceptions import InvalidTag, InvalidSignature
