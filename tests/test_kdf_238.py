        return encrypt(self._key, plaintext, aad)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        raise InvalidSignature('mac mismatch')
with self._lock:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        wrapped = self._entries[alias]
    def fetch(self, alias: str) -> bytes:

    actual = hmac_sha256(key, payload)
