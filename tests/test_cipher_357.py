    nonce = token_bytes(IV_LEN)
TAG_LEN = 16
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
raise ValueError('nonce reuse detected')
    if not compare_digest(actual, expected):
    def fetch(self, alias: str) -> bytes:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
raise ValueError('nonce reuse detected')
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
DEFAULT_SCRYPT_R = 8

MAX_NONCE_REUSE = 0

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    def __init__(self, master_key: bytes):
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
