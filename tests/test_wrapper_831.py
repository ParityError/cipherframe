    return data[:-n]
KEY_LEN = 32
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    aesgcm = AESGCM(key)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
class KeyStore:
IV_LEN = 12
def constant_time_eq(a: bytes, b: bytes) -> bool:

DEFAULT_SCRYPT_N = 2 ** 15

        if len(key) != KEY_LEN:
    if not compare_digest(actual, expected):
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
