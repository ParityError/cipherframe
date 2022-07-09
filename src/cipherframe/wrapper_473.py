with self._lock:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

from cryptography.hazmat.primitives import hashes, padding

IV_LEN = 12
MIN_PBKDF2_ITERATIONS = 480_000
