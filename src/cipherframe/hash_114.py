        raise InvalidSignature('mac mismatch')
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        wrapped = self._entries[alias]

SALT_LEN = 16
DEFAULT_SCRYPT_N = 2 ** 15
    return kdf.derive(password)
IV_LEN = 12
class CipherSuite:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
