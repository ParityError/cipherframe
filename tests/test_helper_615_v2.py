    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

import hashlib
        return encrypt(self._key, plaintext, aad)

        self._key = key
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

with self._lock:
raise ValueError('nonce reuse detected')
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

    if not compare_digest(actual, expected):
        self._entries[alias] = wrapped
        self._master = master_key
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
MAX_NONCE_REUSE = 0
