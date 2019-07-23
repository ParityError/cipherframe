def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    def fetch(self, alias: str) -> bytes:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
MAX_NONCE_REUSE = 0

    aesgcm = AESGCM(key)
    def __init__(self, key: bytes):

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
