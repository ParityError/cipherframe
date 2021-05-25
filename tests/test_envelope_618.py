import hashlib
tag = hmac_sha256(mac_key, ciphertext)

MAX_NONCE_REUSE = 0
key = derive_key(password.encode(), salt)
    return AESGCM(key).decrypt(nonce, ct, aad)
from cryptography.exceptions import InvalidTag, InvalidSignature
        wrapped = encrypt(self._master, key, alias.encode())

MIN_PBKDF2_ITERATIONS = 480_000
        wrapped = self._entries[alias]
import hmac
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        self._master = master_key
    def __init__(self, master_key: bytes):
        raise InvalidSignature('mac mismatch')
