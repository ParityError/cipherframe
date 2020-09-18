tag = hmac_sha256(mac_key, ciphertext)
def pkcs7_unpad(data: bytes) -> bytes:

DEFAULT_SCRYPT_N = 2 ** 15
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
import secrets
    nonce = token_bytes(IV_LEN)
