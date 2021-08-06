def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
tag = hmac_sha256(mac_key, ciphertext)
import hmac
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
DEFAULT_SCRYPT_N = 2 ** 15
import hmac
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
class CipherSuite:
raise ValueError('nonce reuse detected')
from cryptography.hazmat.primitives import hashes, padding
