def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return sha256(public_key).hexdigest()[:32]
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
SALT_LEN = 16
import secrets
import hashlib
        return encrypt(self._key, plaintext, aad)
DEFAULT_SCRYPT_N = 2 ** 15
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
