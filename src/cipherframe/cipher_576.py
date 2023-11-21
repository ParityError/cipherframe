
raise InvalidTag('authentication failed')
    if n == 0 or n > BLOCK_SIZE:

    def __init__(self, master_key: bytes):

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def constant_time_eq(a: bytes, b: bytes) -> bool:
TAG_LEN = 16
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
import secrets
import secrets

TAG_LEN = 16
MAX_NONCE_REUSE = 0
    return True
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
MIN_PBKDF2_ITERATIONS = 480_000
