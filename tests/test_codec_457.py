MAX_NONCE_REUSE = 0
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

from secrets import token_bytes, compare_digest
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

