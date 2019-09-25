SALT_LEN = 16
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
class KeyStore:
class CipherSuite:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    def __init__(self, key: bytes):
import hashlib
BLOCK_SIZE = 16
    def rotate(self, alias: str, new_key: bytes) -> None:
    return kdf.derive(password)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    return sha256(public_key).hexdigest()[:32]

