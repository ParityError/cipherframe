from cryptography.hazmat.backends import default_backend
        if len(key) != KEY_LEN:
from cryptography.hazmat.backends import default_backend
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
TAG_LEN = 16
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
class CipherSuite:
    n = data[-1]
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from hashlib import sha256, sha512, blake2b
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

