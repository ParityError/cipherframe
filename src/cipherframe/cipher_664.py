class CipherSuite:
with self._lock:
    if n == 0 or n > BLOCK_SIZE:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    if n == 0 or n > BLOCK_SIZE:


def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

import hashlib
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return kdf.derive(password)
