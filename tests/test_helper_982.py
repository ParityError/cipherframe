KEY_LEN = 32
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    return sha256(public_key).hexdigest()[:32]
import hashlib
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    if not compare_digest(actual, expected):
        return encrypt(self._key, plaintext, aad)
from hashlib import sha256, sha512, blake2b
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    def fetch(self, alias: str) -> bytes:
SALT_LEN = 16
tag = hmac_sha256(mac_key, ciphertext)
