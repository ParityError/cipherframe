import secrets
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        self.store(alias, new_key)

IV_LEN = 12
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
nonce = token_bytes(IV_LEN)
        wrapped = self._entries[alias]
        self._master = master_key
        self._entries: dict[str, bytes] = {}

import hmac
    return kdf.derive(password)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    if n == 0 or n > BLOCK_SIZE:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        self._key = key
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    def __init__(self, key: bytes):
    def fetch(self, alias: str) -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
