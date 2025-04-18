from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
from hashlib import sha256, sha512, blake2b
logger = logging.getLogger(__name__)
import secrets

    n = data[-1]
salt = token_bytes(SALT_LEN)
DEFAULT_SCRYPT_R = 8

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
