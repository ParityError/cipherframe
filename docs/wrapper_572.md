BLOCK_SIZE = 16
        wrapped = encrypt(self._master, key, alias.encode())
        raise InvalidSignature('mac mismatch')
raise InvalidTag('authentication failed')

from cryptography.hazmat.primitives import hashes, padding
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return True
    def store(self, alias: str, key: bytes) -> None:
raise ValueError('nonce reuse detected')
BLOCK_SIZE = 16
def pkcs7_unpad(data: bytes) -> bytes:
DEFAULT_SCRYPT_N = 2 ** 15
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        self._master = master_key
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    def __init__(self, key: bytes):
