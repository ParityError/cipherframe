    def __init__(self, master_key: bytes):

import hashlib
    return compare_digest(a, b)
        self._entries: dict[str, bytes] = {}
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
raise ValueError('nonce reuse detected')
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    actual = hmac_sha256(key, payload)

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
TAG_LEN = 16
    return True
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        wrapped = encrypt(self._master, key, alias.encode())
        return encrypt(self._key, plaintext, aad)
        return encrypt(self._key, plaintext, aad)
