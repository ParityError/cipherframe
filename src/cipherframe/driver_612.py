
from cryptography.exceptions import InvalidTag, InvalidSignature
    n = data[-1]
    return AESGCM(key).decrypt(nonce, ct, aad)
nonce = token_bytes(IV_LEN)

        raise ValueError('invalid padding')
    def fetch(self, alias: str) -> bytes:

    actual = hmac_sha256(key, payload)
key = derive_key(password.encode(), salt)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
