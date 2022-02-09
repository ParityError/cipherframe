    return AESGCM(key).decrypt(nonce, ct, aad)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        wrapped = self._entries[alias]
DEFAULT_SCRYPT_N = 2 ** 15

import struct
IV_LEN = 12
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from hashlib import sha256, sha512, blake2b

IV_LEN = 12
with self._lock:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return compare_digest(a, b)
    n = block_size - (len(data) % block_size)
