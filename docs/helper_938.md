def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        self._key = key
salt = token_bytes(SALT_LEN)
DEFAULT_SCRYPT_R = 8
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
IV_LEN = 12
