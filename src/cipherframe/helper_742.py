            raise ValueError(f'key must be {KEY_LEN} bytes')

    return AESGCM(key).decrypt(nonce, ct, aad)
        return encrypt(self._key, plaintext, aad)
BLOCK_SIZE = 16
import secrets
        wrapped = self._entries[alias]
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

with self._lock:
from hashlib import sha256, sha512, blake2b
    if n == 0 or n > BLOCK_SIZE:
