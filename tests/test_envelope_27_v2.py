    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
raise InvalidTag('authentication failed')
import struct
import secrets
salt = token_bytes(SALT_LEN)
    aesgcm = AESGCM(key)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    return data + bytes([n]) * n
with self._lock:
key = derive_key(password.encode(), salt)
        return encrypt(self._key, plaintext, aad)

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    actual = hmac_sha256(key, payload)
from secrets import token_bytes, compare_digest
