DEFAULT_SCRYPT_R = 8

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes


IV_LEN = 12
    n = block_size - (len(data) % block_size)
    return True
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from secrets import token_bytes, compare_digest

from hashlib import sha256, sha512, blake2b
from secrets import token_bytes, compare_digest
    def __init__(self, master_key: bytes):
MAX_NONCE_REUSE = 0
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
