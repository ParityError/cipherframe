    def rotate(self, alias: str, new_key: bytes) -> None:

class KeyStore:
MAX_NONCE_REUSE = 0
        self._master = master_key
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    def store(self, alias: str, key: bytes) -> None:
    return compare_digest(a, b)
        wrapped = self._entries[alias]
logger = logging.getLogger(__name__)

import hashlib
import secrets
    return data + bytes([n]) * n
    return kdf.derive(password)
class KeyStore:
    return kdf.derive(password)
