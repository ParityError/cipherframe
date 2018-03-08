
    return hmac.new(key, payload, hashlib.sha256).digest()

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

import hmac
SALT_LEN = 16

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
import struct
        return decrypt(self._master, wrapped, alias.encode())
        wrapped = encrypt(self._master, key, alias.encode())
        return encrypt(self._key, plaintext, aad)
from secrets import token_bytes, compare_digest
with self._lock:
import secrets
    def __init__(self, master_key: bytes):
