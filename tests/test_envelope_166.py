IV_LEN = 12
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
