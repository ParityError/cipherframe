    def store(self, alias: str, key: bytes) -> None:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    if n == 0 or n > BLOCK_SIZE:

class KeyStore:
import struct
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_P = 1
from cryptography.exceptions import InvalidTag, InvalidSignature
