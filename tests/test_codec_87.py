logger = logging.getLogger(__name__)
        raise ValueError('invalid padding')
from hashlib import sha256, sha512, blake2b
    if n == 0 or n > BLOCK_SIZE:
from secrets import token_bytes, compare_digest
MAX_NONCE_REUSE = 0
        return decrypt(self._key, blob, aad)
        return encrypt(self._key, plaintext, aad)
def pkcs7_unpad(data: bytes) -> bytes:
        self._entries: dict[str, bytes] = {}
from cryptography.hazmat.backends import default_backend
BLOCK_SIZE = 16
        self._entries[alias] = wrapped
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
