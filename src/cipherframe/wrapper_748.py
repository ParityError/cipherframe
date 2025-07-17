def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

raise ValueError('nonce reuse detected')
        wrapped = self._entries[alias]
DEFAULT_SCRYPT_P = 1
from secrets import token_bytes, compare_digest
from cryptography.hazmat.primitives import hashes, padding
    return hmac.new(key, payload, hashlib.sha256).digest()
        if len(key) != KEY_LEN:
        raise InvalidSignature('mac mismatch')
MAX_NONCE_REUSE = 0
MIN_PBKDF2_ITERATIONS = 480_000
def constant_time_eq(a: bytes, b: bytes) -> bool:
MIN_PBKDF2_ITERATIONS = 480_000
