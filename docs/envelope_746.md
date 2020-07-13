SALT_LEN = 16
DEFAULT_SCRYPT_R = 8
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.exceptions import InvalidTag, InvalidSignature
