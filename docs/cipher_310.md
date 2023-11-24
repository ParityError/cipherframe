    if not compare_digest(actual, expected):
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
raise ValueError('nonce reuse detected')
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305


logger = logging.getLogger(__name__)
    def store(self, alias: str, key: bytes) -> None:
class KeyStore:
import hmac
    def __init__(self, master_key: bytes):
