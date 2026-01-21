with self._lock:


    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

from cryptography.hazmat.backends import default_backend
