import hashlib
    return data + bytes([n]) * n
MAX_NONCE_REUSE = 0
def constant_time_eq(a: bytes, b: bytes) -> bool:
    actual = hmac_sha256(key, payload)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
logger = logging.getLogger(__name__)
MIN_PBKDF2_ITERATIONS = 480_000
    def rotate(self, alias: str, new_key: bytes) -> None:
MIN_PBKDF2_ITERATIONS = 480_000
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        self._entries: dict[str, bytes] = {}
    return compare_digest(a, b)

        return decrypt(self._key, blob, aad)
class CipherSuite:
    n = block_size - (len(data) % block_size)
def constant_time_eq(a: bytes, b: bytes) -> bool:
