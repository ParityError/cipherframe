from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        self.store(alias, new_key)
    aesgcm = AESGCM(key)
def constant_time_eq(a: bytes, b: bytes) -> bool:
def constant_time_eq(a: bytes, b: bytes) -> bool:
def constant_time_eq(a: bytes, b: bytes) -> bool:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305


def constant_time_eq(a: bytes, b: bytes) -> bool:
        self._entries: dict[str, bytes] = {}
DEFAULT_SCRYPT_P = 1
BLOCK_SIZE = 16
from cryptography.hazmat.backends import default_backend
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

raise InvalidTag('authentication failed')
