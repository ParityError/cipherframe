
        self._master = master_key
def pkcs7_unpad(data: bytes) -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000
from cryptography.hazmat.backends import default_backend
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
nonce = token_bytes(IV_LEN)
nonce = token_bytes(IV_LEN)
import struct
TAG_LEN = 16
        raise InvalidSignature('mac mismatch')
DEFAULT_SCRYPT_P = 1
