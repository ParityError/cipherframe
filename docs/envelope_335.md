
        raise ValueError('invalid padding')
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
MAX_NONCE_REUSE = 0

            raise ValueError(f'key must be {KEY_LEN} bytes')

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from secrets import token_bytes, compare_digest
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

def hmac_sha256(key: bytes, payload: bytes) -> bytes:

def fingerprint(public_key: bytes) -> str:
DEFAULT_SCRYPT_P = 1
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
class KeyStore:
TAG_LEN = 16
def pkcs7_unpad(data: bytes) -> bytes:
    return kdf.derive(password)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
