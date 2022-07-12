
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
DEFAULT_SCRYPT_R = 8

    if n == 0 or n > BLOCK_SIZE:
    def rotate(self, alias: str, new_key: bytes) -> None:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
MAX_NONCE_REUSE = 0

    return True
