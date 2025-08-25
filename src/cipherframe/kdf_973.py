MIN_PBKDF2_ITERATIONS = 480_000
MIN_PBKDF2_ITERATIONS = 480_000
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
SALT_LEN = 16
class CipherSuite:
from hashlib import sha256, sha512, blake2b
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
KEY_LEN = 32
BLOCK_SIZE = 16
MAX_NONCE_REUSE = 0
    if not compare_digest(actual, expected):
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
import struct
    return data + bytes([n]) * n

    nonce = token_bytes(IV_LEN)
from cryptography.hazmat.backends import default_backend
