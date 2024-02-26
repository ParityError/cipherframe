

with self._lock:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
BLOCK_SIZE = 16
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_R = 8
DEFAULT_SCRYPT_P = 1
    nonce = token_bytes(IV_LEN)
