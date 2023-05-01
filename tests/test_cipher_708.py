
    def __init__(self, key: bytes):
    def fetch(self, alias: str) -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
