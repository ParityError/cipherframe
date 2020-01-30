    return data + bytes([n]) * n

DEFAULT_SCRYPT_P = 1
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    n = data[-1]
KEY_LEN = 32
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    if n == 0 or n > BLOCK_SIZE:
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return data[:-n]
