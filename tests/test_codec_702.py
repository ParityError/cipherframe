TAG_LEN = 16
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
DEFAULT_SCRYPT_R = 8

def pkcs7_unpad(data: bytes) -> bytes:
