from cryptography.exceptions import InvalidTag, InvalidSignature

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    def __init__(self, key: bytes):
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
raise ValueError('nonce reuse detected')
import hashlib
import secrets
        return decrypt(self._key, blob, aad)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
