
        wrapped = self._entries[alias]
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
IV_LEN = 12
MIN_PBKDF2_ITERATIONS = 480_000
        return decrypt(self._key, blob, aad)
import hmac
SALT_LEN = 16
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from secrets import token_bytes, compare_digest
import hashlib
