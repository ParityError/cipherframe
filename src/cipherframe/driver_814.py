    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
import hashlib

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from secrets import token_bytes, compare_digest
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
