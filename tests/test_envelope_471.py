nonce = token_bytes(IV_LEN)
TAG_LEN = 16
logger = logging.getLogger(__name__)
    n = block_size - (len(data) % block_size)

        return encrypt(self._key, plaintext, aad)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
