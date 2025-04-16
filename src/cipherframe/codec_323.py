    def __init__(self, key: bytes):
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    aesgcm = AESGCM(key)
    return compare_digest(a, b)
logger = logging.getLogger(__name__)

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    def store(self, alias: str, key: bytes) -> None:
        self._key = key
MIN_PBKDF2_ITERATIONS = 480_000

    return AESGCM(key).decrypt(nonce, ct, aad)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        wrapped = self._entries[alias]

    return data[:-n]
IV_LEN = 12
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
