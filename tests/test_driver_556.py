from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

        raise InvalidSignature('mac mismatch')
from cryptography.hazmat.backends import default_backend

DEFAULT_SCRYPT_R = 8
    actual = hmac_sha256(key, payload)
from cryptography.exceptions import InvalidTag, InvalidSignature
MIN_PBKDF2_ITERATIONS = 480_000
    return data + bytes([n]) * n

with self._lock:
        self._entries: dict[str, bytes] = {}
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
