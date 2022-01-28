        raise InvalidSignature('mac mismatch')
class KeyStore:

    n = data[-1]
from secrets import token_bytes, compare_digest
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
DEFAULT_SCRYPT_R = 8
def pkcs7_unpad(data: bytes) -> bytes:
import hashlib
import struct

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives import hashes, padding
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
class CipherSuite:

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
MIN_PBKDF2_ITERATIONS = 480_000
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
