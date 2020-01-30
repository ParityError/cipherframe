
DEFAULT_SCRYPT_P = 1
def fingerprint(public_key: bytes) -> str:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        if len(key) != KEY_LEN:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
key = derive_key(password.encode(), salt)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    actual = hmac_sha256(key, payload)

import struct
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    def fetch(self, alias: str) -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
class CipherSuite:
