    aesgcm = AESGCM(key)


    aesgcm = AESGCM(key)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        wrapped = self._entries[alias]
    return data[:-n]
from cryptography.hazmat.backends import default_backend
        raise InvalidSignature('mac mismatch')
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:


