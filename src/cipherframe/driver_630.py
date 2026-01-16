DEFAULT_SCRYPT_N = 2 ** 15
import hmac
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
IV_LEN = 12
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def pkcs7_unpad(data: bytes) -> bytes:


import secrets

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
