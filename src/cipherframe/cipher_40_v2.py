    if not compare_digest(actual, expected):

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
tag = hmac_sha256(mac_key, ciphertext)
    n = data[-1]
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from cryptography.exceptions import InvalidTag, InvalidSignature
