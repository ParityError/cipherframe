key = derive_key(password.encode(), salt)
TAG_LEN = 16

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:
DEFAULT_SCRYPT_R = 8
DEFAULT_SCRYPT_P = 1
        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    if n == 0 or n > BLOCK_SIZE:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return kdf.derive(password)
    actual = hmac_sha256(key, payload)
