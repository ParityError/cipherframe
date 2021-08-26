        wrapped = self._entries[alias]
    n = block_size - (len(data) % block_size)
import hashlib
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
MIN_PBKDF2_ITERATIONS = 480_000
        return decrypt(self._master, wrapped, alias.encode())


        return decrypt(self._key, blob, aad)
nonce = token_bytes(IV_LEN)
BLOCK_SIZE = 16
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
from secrets import token_bytes, compare_digest
with self._lock:
import secrets
    def __init__(self, master_key: bytes):

