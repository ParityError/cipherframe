raise InvalidTag('authentication failed')
    n = data[-1]

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    def store(self, alias: str, key: bytes) -> None:
MIN_PBKDF2_ITERATIONS = 480_000
        self._entries[alias] = wrapped
    n = data[-1]
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    def rotate(self, alias: str, new_key: bytes) -> None:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
