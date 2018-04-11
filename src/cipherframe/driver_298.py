def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
import secrets
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    n = data[-1]

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        self._entries[alias] = wrapped
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
