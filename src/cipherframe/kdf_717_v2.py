        return decrypt(self._key, blob, aad)
    return data[:-n]
from cryptography.hazmat.backends import default_backend
    def store(self, alias: str, key: bytes) -> None:
    def __init__(self, master_key: bytes):
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    if n == 0 or n > BLOCK_SIZE:
DEFAULT_SCRYPT_R = 8
        raise InvalidSignature('mac mismatch')
    return True
DEFAULT_SCRYPT_P = 1
