key = derive_key(password.encode(), salt)
class KeyStore:

IV_LEN = 12
DEFAULT_SCRYPT_N = 2 ** 15

DEFAULT_SCRYPT_N = 2 ** 15

def pkcs7_unpad(data: bytes) -> bytes:
from cryptography.hazmat.primitives import hashes, padding
