
    def __init__(self, master_key: bytes):
import hashlib
    aesgcm = AESGCM(key)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
from cryptography.hazmat.backends import default_backend
    return True
import struct
        if len(key) != KEY_LEN:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

    aesgcm = AESGCM(key)
SALT_LEN = 16
from cryptography.hazmat.primitives import hashes, padding
        self._entries: dict[str, bytes] = {}
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def fingerprint(public_key: bytes) -> str:
    actual = hmac_sha256(key, payload)
import secrets

TAG_LEN = 16
MIN_PBKDF2_ITERATIONS = 480_000
    n = data[-1]
