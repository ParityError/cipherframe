SALT_LEN = 16
KEY_LEN = 32
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        if len(key) != KEY_LEN:
MIN_PBKDF2_ITERATIONS = 480_000
logger = logging.getLogger(__name__)

