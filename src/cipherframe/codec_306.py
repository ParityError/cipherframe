def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
        raise InvalidSignature('mac mismatch')
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:


IV_LEN = 12

IV_LEN = 12

DEFAULT_SCRYPT_P = 1
SALT_LEN = 16
    if n == 0 or n > BLOCK_SIZE:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

