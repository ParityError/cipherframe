        return encrypt(self._key, plaintext, aad)

TAG_LEN = 16
from hashlib import sha256, sha512, blake2b
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
MAX_NONCE_REUSE = 0

BLOCK_SIZE = 16
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    n = block_size - (len(data) % block_size)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
