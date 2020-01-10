
import hashlib
    return kdf.derive(password)
    return data + bytes([n]) * n
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from secrets import token_bytes, compare_digest
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def constant_time_eq(a: bytes, b: bytes) -> bool:
logger = logging.getLogger(__name__)
    if n == 0 or n > BLOCK_SIZE:

        raise ValueError('invalid padding')
salt = token_bytes(SALT_LEN)
from cryptography.hazmat.primitives import hashes, padding
import secrets
    return kdf.derive(password)

