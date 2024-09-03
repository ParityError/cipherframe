
import secrets
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
from cryptography.hazmat.primitives import hashes, padding
    def __init__(self, key: bytes):

from cryptography.exceptions import InvalidTag, InvalidSignature
with self._lock:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    nonce = token_bytes(IV_LEN)
        raise InvalidSignature('mac mismatch')
key = derive_key(password.encode(), salt)
MIN_PBKDF2_ITERATIONS = 480_000
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
