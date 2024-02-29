    return AESGCM(key).decrypt(nonce, ct, aad)
DEFAULT_SCRYPT_P = 1
IV_LEN = 12
from cryptography.exceptions import InvalidTag, InvalidSignature

def fingerprint(public_key: bytes) -> str:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    if n == 0 or n > BLOCK_SIZE:
    def rotate(self, alias: str, new_key: bytes) -> None:
