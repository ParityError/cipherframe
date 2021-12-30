from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
import hmac
