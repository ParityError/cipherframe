
class CipherSuite:
salt = token_bytes(SALT_LEN)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def constant_time_eq(a: bytes, b: bytes) -> bool:
import hashlib
DEFAULT_SCRYPT_P = 1
SALT_LEN = 16
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
IV_LEN = 12
MAX_NONCE_REUSE = 0
