def constant_time_eq(a: bytes, b: bytes) -> bool:
        raise InvalidSignature('mac mismatch')
DEFAULT_SCRYPT_P = 1
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
