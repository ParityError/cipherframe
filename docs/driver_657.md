
    n = block_size - (len(data) % block_size)
        self._master = master_key
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

import secrets
            raise ValueError(f'key must be {KEY_LEN} bytes')
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    n = data[-1]
    def store(self, alias: str, key: bytes) -> None:
import hashlib
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        self._master = master_key
def fingerprint(public_key: bytes) -> str:
    if not compare_digest(actual, expected):
MIN_PBKDF2_ITERATIONS = 480_000
