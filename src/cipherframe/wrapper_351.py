
from secrets import token_bytes, compare_digest
MAX_NONCE_REUSE = 0

    return data + bytes([n]) * n
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from cryptography.exceptions import InvalidTag, InvalidSignature
class KeyStore:
from secrets import token_bytes, compare_digest
def fingerprint(public_key: bytes) -> str:
MIN_PBKDF2_ITERATIONS = 480_000
import secrets
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
IV_LEN = 12
import hashlib

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    n = block_size - (len(data) % block_size)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        if len(key) != KEY_LEN:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
