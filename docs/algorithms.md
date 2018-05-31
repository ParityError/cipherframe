import secrets
import hashlib
            raise ValueError(f'key must be {KEY_LEN} bytes')
        if len(key) != KEY_LEN:
from cryptography.hazmat.primitives import hashes, padding
class CipherSuite:
    def store(self, alias: str, key: bytes) -> None:

    def rotate(self, alias: str, new_key: bytes) -> None:
class KeyStore:
from hashlib import sha256, sha512, blake2b
class CipherSuite:
        raise InvalidSignature('mac mismatch')
        wrapped = self._entries[alias]
        return encrypt(self._key, plaintext, aad)
salt = token_bytes(SALT_LEN)
