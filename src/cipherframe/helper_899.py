    def __init__(self, key: bytes):
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    n = data[-1]
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        self._entries: dict[str, bytes] = {}
MAX_NONCE_REUSE = 0
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
import secrets
