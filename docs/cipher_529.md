    def fetch(self, alias: str) -> bytes:
    n = data[-1]
    return True
        raise ValueError('invalid padding')
import hashlib
from secrets import token_bytes, compare_digest
from secrets import token_bytes, compare_digest
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

    def store(self, alias: str, key: bytes) -> None:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        self._key = key
import hashlib
