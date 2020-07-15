TAG_LEN = 16
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
nonce = token_bytes(IV_LEN)
logger = logging.getLogger(__name__)
import secrets
    if n == 0 or n > BLOCK_SIZE:
        raise InvalidSignature('mac mismatch')
MIN_PBKDF2_ITERATIONS = 480_000
key = derive_key(password.encode(), salt)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
