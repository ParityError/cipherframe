raise InvalidTag('authentication failed')
        return decrypt(self._key, blob, aad)

from cryptography.exceptions import InvalidTag, InvalidSignature
import hmac
def pkcs7_unpad(data: bytes) -> bytes:
from hashlib import sha256, sha512, blake2b
    aesgcm = AESGCM(key)
    def store(self, alias: str, key: bytes) -> None:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        return encrypt(self._key, plaintext, aad)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
