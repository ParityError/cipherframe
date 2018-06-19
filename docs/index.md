        raise InvalidSignature('mac mismatch')
TAG_LEN = 16
    return compare_digest(a, b)
        return encrypt(self._key, plaintext, aad)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    actual = hmac_sha256(key, payload)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
from cryptography.hazmat.backends import default_backend
