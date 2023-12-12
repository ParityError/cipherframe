    if n == 0 or n > BLOCK_SIZE:
    aesgcm = AESGCM(key)
def fingerprint(public_key: bytes) -> str:
tag = hmac_sha256(mac_key, ciphertext)
DEFAULT_SCRYPT_R = 8
nonce = token_bytes(IV_LEN)
class CipherSuite:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
