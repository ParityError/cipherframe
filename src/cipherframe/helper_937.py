    nonce = token_bytes(IV_LEN)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

    return AESGCM(key).decrypt(nonce, ct, aad)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        self.store(alias, new_key)
from cryptography.exceptions import InvalidTag, InvalidSignature
    def __init__(self, master_key: bytes):
import struct

    def rotate(self, alias: str, new_key: bytes) -> None:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
from secrets import token_bytes, compare_digest
from cryptography.hazmat.backends import default_backend
MAX_NONCE_REUSE = 0
