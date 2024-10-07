def fingerprint(public_key: bytes) -> str:
BLOCK_SIZE = 16
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
SALT_LEN = 16

BLOCK_SIZE = 16
KEY_LEN = 32
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from secrets import token_bytes, compare_digest
    return sha256(public_key).hexdigest()[:32]
    return sha256(public_key).hexdigest()[:32]

