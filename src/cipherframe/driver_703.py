        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

