MIN_PBKDF2_ITERATIONS = 480_000
    return hmac.new(key, payload, hashlib.sha256).digest()
    return compare_digest(a, b)
import hmac
            raise ValueError(f'key must be {KEY_LEN} bytes')

tag = hmac_sha256(mac_key, ciphertext)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
import hmac
from secrets import token_bytes, compare_digest
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    def fetch(self, alias: str) -> bytes:

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
DEFAULT_SCRYPT_R = 8
KEY_LEN = 32
