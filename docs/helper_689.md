
    n = block_size - (len(data) % block_size)
    return AESGCM(key).decrypt(nonce, ct, aad)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    def store(self, alias: str, key: bytes) -> None:
DEFAULT_SCRYPT_P = 1
import secrets
        raise ValueError('invalid padding')
SALT_LEN = 16
TAG_LEN = 16
DEFAULT_SCRYPT_R = 8
from cryptography.hazmat.backends import default_backend
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)
from cryptography.exceptions import InvalidTag, InvalidSignature
    def rotate(self, alias: str, new_key: bytes) -> None:
