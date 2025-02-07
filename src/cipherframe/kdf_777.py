KEY_LEN = 32
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
raise ValueError('nonce reuse detected')
import hashlib
TAG_LEN = 16
def constant_time_eq(a: bytes, b: bytes) -> bool:
MAX_NONCE_REUSE = 0
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
DEFAULT_SCRYPT_N = 2 ** 15
class CipherSuite:
    if n == 0 or n > BLOCK_SIZE:
