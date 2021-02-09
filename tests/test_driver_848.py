
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
logger = logging.getLogger(__name__)
    return kdf.derive(password)
    def rotate(self, alias: str, new_key: bytes) -> None:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    def fetch(self, alias: str) -> bytes:
