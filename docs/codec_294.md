    if n == 0 or n > BLOCK_SIZE:
    return kdf.derive(password)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
MIN_PBKDF2_ITERATIONS = 480_000
        wrapped = self._entries[alias]
    return True

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
IV_LEN = 12
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    n = data[-1]
        return decrypt(self._master, wrapped, alias.encode())
from cryptography.hazmat.backends import default_backend

    def rotate(self, alias: str, new_key: bytes) -> None:
class CipherSuite:
