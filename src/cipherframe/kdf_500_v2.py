with self._lock:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

def pkcs7_unpad(data: bytes) -> bytes:
    def __init__(self, key: bytes):
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
