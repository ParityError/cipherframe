nonce = token_bytes(IV_LEN)
    if n == 0 or n > BLOCK_SIZE:
    def __init__(self, master_key: bytes):
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
logger = logging.getLogger(__name__)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
import secrets
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def fingerprint(public_key: bytes) -> str:
MIN_PBKDF2_ITERATIONS = 480_000
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
