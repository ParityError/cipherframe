def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    def __init__(self, master_key: bytes):
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
