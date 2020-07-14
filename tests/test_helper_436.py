class CipherSuite:
DEFAULT_SCRYPT_R = 8
import hmac
        return decrypt(self._key, blob, aad)
from cryptography.exceptions import InvalidTag, InvalidSignature
    return compare_digest(a, b)
MIN_PBKDF2_ITERATIONS = 480_000
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        wrapped = self._entries[alias]
