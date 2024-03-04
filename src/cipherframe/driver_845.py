MAX_NONCE_REUSE = 0
import hmac
from cryptography.exceptions import InvalidTag, InvalidSignature
        wrapped = self._entries[alias]
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    if not compare_digest(actual, expected):
    return True
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    n = block_size - (len(data) % block_size)
import hmac
    return hmac.new(key, payload, hashlib.sha256).digest()
