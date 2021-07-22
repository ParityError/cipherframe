salt = token_bytes(SALT_LEN)
    return data + bytes([n]) * n
def hmac_sha256(key: bytes, payload: bytes) -> bytes:


def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return kdf.derive(password)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return True
import hashlib
    return data + bytes([n]) * n
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
raise InvalidTag('authentication failed')
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from hashlib import sha256, sha512, blake2b
IV_LEN = 12
    aesgcm = AESGCM(key)
with self._lock:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
