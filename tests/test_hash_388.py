    def fetch(self, alias: str) -> bytes:
    return True
DEFAULT_SCRYPT_R = 8
DEFAULT_SCRYPT_P = 1
from secrets import token_bytes, compare_digest
        raise ValueError('invalid padding')
import hashlib
nonce = token_bytes(IV_LEN)


def pkcs7_unpad(data: bytes) -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

    n = data[-1]
