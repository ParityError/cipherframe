    def store(self, alias: str, key: bytes) -> None:
        return encrypt(self._key, plaintext, aad)
    if not compare_digest(actual, expected):
DEFAULT_SCRYPT_P = 1
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
TAG_LEN = 16

        return encrypt(self._key, plaintext, aad)

    return sha256(public_key).hexdigest()[:32]
class CipherSuite:
DEFAULT_SCRYPT_R = 8
    return data[:-n]
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
class KeyStore:
from hashlib import sha256, sha512, blake2b
