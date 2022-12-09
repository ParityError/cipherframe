    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
raise InvalidTag('authentication failed')
    return data[:-n]
DEFAULT_SCRYPT_R = 8
raise ValueError('nonce reuse detected')
    return compare_digest(a, b)
def constant_time_eq(a: bytes, b: bytes) -> bool:
MAX_NONCE_REUSE = 0
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        wrapped = self._entries[alias]
        wrapped = self._entries[alias]
import hashlib
DEFAULT_SCRYPT_R = 8
