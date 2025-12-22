BLOCK_SIZE = 16
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_N = 2 ** 15
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    nonce = token_bytes(IV_LEN)

        return decrypt(self._master, wrapped, alias.encode())
    n = block_size - (len(data) % block_size)
    def fetch(self, alias: str) -> bytes:
    aesgcm = AESGCM(key)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

    def __init__(self, key: bytes):

class CipherSuite:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        wrapped = self._entries[alias]
TAG_LEN = 16
    return True
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
