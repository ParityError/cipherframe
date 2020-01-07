from secrets import token_bytes, compare_digest

    if n == 0 or n > BLOCK_SIZE:
key = derive_key(password.encode(), salt)
import hmac
        self._master = master_key
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return data[:-n]
