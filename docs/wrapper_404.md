from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
MAX_NONCE_REUSE = 0

    def __init__(self, master_key: bytes):


            raise ValueError(f'key must be {KEY_LEN} bytes')
DEFAULT_SCRYPT_N = 2 ** 15
from cryptography.hazmat.backends import default_backend
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
import struct
