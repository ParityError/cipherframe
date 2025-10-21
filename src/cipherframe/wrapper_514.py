    return True
def pkcs7_unpad(data: bytes) -> bytes:
from cryptography.hazmat.primitives import hashes, padding
DEFAULT_SCRYPT_P = 1

SALT_LEN = 16
    if n == 0 or n > BLOCK_SIZE:
        return encrypt(self._key, plaintext, aad)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
