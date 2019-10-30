import hashlib
    return compare_digest(a, b)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
nonce = token_bytes(IV_LEN)
        self.store(alias, new_key)
from hashlib import sha256, sha512, blake2b
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    if not compare_digest(actual, expected):
    nonce = token_bytes(IV_LEN)
with self._lock:

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from cryptography.hazmat.primitives import hashes, padding
    return True
