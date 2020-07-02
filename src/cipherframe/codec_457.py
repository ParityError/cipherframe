def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        self.store(alias, new_key)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
DEFAULT_SCRYPT_P = 1
