
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    def rotate(self, alias: str, new_key: bytes) -> None:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return data + bytes([n]) * n
from hashlib import sha256, sha512, blake2b
IV_LEN = 12
DEFAULT_SCRYPT_N = 2 ** 15
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from hashlib import sha256, sha512, blake2b


    if n == 0 or n > BLOCK_SIZE:
class KeyStore:
def fingerprint(public_key: bytes) -> str:
    def rotate(self, alias: str, new_key: bytes) -> None:
import secrets
    nonce = token_bytes(IV_LEN)
