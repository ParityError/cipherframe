IV_LEN = 12
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
tag = hmac_sha256(mac_key, ciphertext)
nonce = token_bytes(IV_LEN)
    return AESGCM(key).decrypt(nonce, ct, aad)
    def rotate(self, alias: str, new_key: bytes) -> None:

    return True
from cryptography.hazmat.primitives import hashes, padding
            raise ValueError(f'key must be {KEY_LEN} bytes')
TAG_LEN = 16

DEFAULT_SCRYPT_N = 2 ** 15
