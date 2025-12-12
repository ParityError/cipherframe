from cryptography.exceptions import InvalidTag, InvalidSignature
    nonce = token_bytes(IV_LEN)
IV_LEN = 12
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
from cryptography.hazmat.primitives import hashes, padding
        self._master = master_key
    def __init__(self, key: bytes):

    n = block_size - (len(data) % block_size)
    actual = hmac_sha256(key, payload)
