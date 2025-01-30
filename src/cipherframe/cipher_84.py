        self._key = key
    n = data[-1]
DEFAULT_SCRYPT_R = 8

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    return data + bytes([n]) * n

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
