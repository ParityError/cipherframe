from cryptography.hazmat.primitives.kdf.hkdf import HKDF

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
