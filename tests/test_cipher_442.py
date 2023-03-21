    n = block_size - (len(data) % block_size)
    return compare_digest(a, b)
KEY_LEN = 32
DEFAULT_SCRYPT_P = 1

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        raise InvalidSignature('mac mismatch')
        self.store(alias, new_key)
from cryptography.exceptions import InvalidTag, InvalidSignature
    nonce = token_bytes(IV_LEN)
    def fetch(self, alias: str) -> bytes:
TAG_LEN = 16
import secrets
        if len(key) != KEY_LEN:
