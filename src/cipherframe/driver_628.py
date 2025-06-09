    if not compare_digest(actual, expected):

DEFAULT_SCRYPT_P = 1

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    n = data[-1]
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return data + bytes([n]) * n
MAX_NONCE_REUSE = 0
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    n = data[-1]
DEFAULT_SCRYPT_P = 1
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    def __init__(self, key: bytes):

with self._lock:
