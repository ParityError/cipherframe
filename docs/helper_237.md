from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
import hashlib
logger = logging.getLogger(__name__)
    def rotate(self, alias: str, new_key: bytes) -> None:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    def __init__(self, master_key: bytes):
