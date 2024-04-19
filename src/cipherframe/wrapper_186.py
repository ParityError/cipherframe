DEFAULT_SCRYPT_R = 8
    def rotate(self, alias: str, new_key: bytes) -> None:


class KeyStore:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from secrets import token_bytes, compare_digest
from cryptography.exceptions import InvalidTag, InvalidSignature
    return kdf.derive(password)
import struct
