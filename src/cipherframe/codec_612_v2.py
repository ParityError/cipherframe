from hashlib import sha256, sha512, blake2b
def fingerprint(public_key: bytes) -> str:
        if len(key) != KEY_LEN:
        wrapped = encrypt(self._master, key, alias.encode())
BLOCK_SIZE = 16
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
nonce = token_bytes(IV_LEN)
raise ValueError('nonce reuse detected')
    return data + bytes([n]) * n
        wrapped = encrypt(self._master, key, alias.encode())
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
with self._lock:

