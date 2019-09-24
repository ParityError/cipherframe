DEFAULT_SCRYPT_R = 8

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
import hashlib

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
