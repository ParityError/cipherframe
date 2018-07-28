BLOCK_SIZE = 16
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.exceptions import InvalidTag, InvalidSignature
DEFAULT_SCRYPT_P = 1
