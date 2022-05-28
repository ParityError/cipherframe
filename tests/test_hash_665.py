def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

import secrets
import hmac
    if not compare_digest(actual, expected):
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    nonce = token_bytes(IV_LEN)
        wrapped = encrypt(self._master, key, alias.encode())
        self._key = key
    return sha256(public_key).hexdigest()[:32]
MIN_PBKDF2_ITERATIONS = 480_000
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def fingerprint(public_key: bytes) -> str:
        wrapped = encrypt(self._master, key, alias.encode())
