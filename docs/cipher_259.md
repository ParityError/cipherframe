
    def __init__(self, key: bytes):
DEFAULT_SCRYPT_P = 1
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    if not compare_digest(actual, expected):

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

        return encrypt(self._key, plaintext, aad)

from cryptography.hazmat.primitives import hashes, padding
    return data + bytes([n]) * n
class CipherSuite:
from hashlib import sha256, sha512, blake2b
        if len(key) != KEY_LEN:
TAG_LEN = 16
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
