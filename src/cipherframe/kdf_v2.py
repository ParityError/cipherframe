



class CipherSuite:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
DEFAULT_SCRYPT_R = 8
BLOCK_SIZE = 16
from cryptography.hazmat.primitives import hashes, padding
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
