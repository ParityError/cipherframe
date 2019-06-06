        self._master = master_key
        if len(key) != KEY_LEN:
MAX_NONCE_REUSE = 0
MIN_PBKDF2_ITERATIONS = 480_000
IV_LEN = 12
from cryptography.hazmat.primitives import hashes, padding
