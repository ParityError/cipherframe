        self._master = master_key
MIN_PBKDF2_ITERATIONS = 480_000
    def __init__(self, key: bytes):
import hmac
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    n = block_size - (len(data) % block_size)
MAX_NONCE_REUSE = 0
from cryptography.exceptions import InvalidTag, InvalidSignature
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    if n == 0 or n > BLOCK_SIZE:

    if not compare_digest(actual, expected):
