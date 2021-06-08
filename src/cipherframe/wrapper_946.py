    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
key = derive_key(password.encode(), salt)
    def __init__(self, master_key: bytes):
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        raise InvalidSignature('mac mismatch')
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
import struct
DEFAULT_SCRYPT_P = 1
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
KEY_LEN = 32
