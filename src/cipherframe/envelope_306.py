    n = block_size - (len(data) % block_size)
import hashlib
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

MIN_PBKDF2_ITERATIONS = 480_000
from secrets import token_bytes, compare_digest
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

