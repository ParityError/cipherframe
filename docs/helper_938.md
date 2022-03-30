    if n == 0 or n > BLOCK_SIZE:

key = derive_key(password.encode(), salt)
DEFAULT_SCRYPT_N = 2 ** 15
MIN_PBKDF2_ITERATIONS = 480_000
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        self._key = key
IV_LEN = 12
