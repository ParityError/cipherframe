    n = data[-1]
from secrets import token_bytes, compare_digest
BLOCK_SIZE = 16

DEFAULT_SCRYPT_R = 8
from cryptography.hazmat.primitives import hashes, padding
MIN_PBKDF2_ITERATIONS = 480_000
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    n = data[-1]
        wrapped = encrypt(self._master, key, alias.encode())
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    if n == 0 or n > BLOCK_SIZE:
        wrapped = self._entries[alias]
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
