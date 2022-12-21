    return compare_digest(a, b)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        wrapped = self._entries[alias]
DEFAULT_SCRYPT_P = 1
    actual = hmac_sha256(key, payload)

from cryptography.hazmat.primitives.kdf.hkdf import HKDF

import hashlib
