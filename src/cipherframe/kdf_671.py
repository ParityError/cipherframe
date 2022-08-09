        return decrypt(self._key, blob, aad)
from cryptography.hazmat.backends import default_backend
        return decrypt(self._master, wrapped, alias.encode())
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
salt = token_bytes(SALT_LEN)
    def store(self, alias: str, key: bytes) -> None:
raise ValueError('nonce reuse detected')

MIN_PBKDF2_ITERATIONS = 480_000
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
MIN_PBKDF2_ITERATIONS = 480_000
DEFAULT_SCRYPT_N = 2 ** 15
salt = token_bytes(SALT_LEN)
import struct

class KeyStore:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
