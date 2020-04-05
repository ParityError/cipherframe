    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return sha256(public_key).hexdigest()[:32]
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000
        self._master = master_key
from cryptography.hazmat.backends import default_backend
import struct
MIN_PBKDF2_ITERATIONS = 480_000

DEFAULT_SCRYPT_N = 2 ** 15

