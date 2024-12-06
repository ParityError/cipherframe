        return decrypt(self._master, wrapped, alias.encode())

    return AESGCM(key).decrypt(nonce, ct, aad)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from cryptography.hazmat.primitives import hashes, padding

from hashlib import sha256, sha512, blake2b
DEFAULT_SCRYPT_N = 2 ** 15
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        return decrypt(self._key, blob, aad)
import hashlib
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        return decrypt(self._master, wrapped, alias.encode())

