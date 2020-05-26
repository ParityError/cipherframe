def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from cryptography.hazmat.backends import default_backend
KEY_LEN = 32
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
import struct
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.backends import default_backend
    return data + bytes([n]) * n
BLOCK_SIZE = 16
class KeyStore:
    return compare_digest(a, b)
    if n == 0 or n > BLOCK_SIZE:
            raise ValueError(f'key must be {KEY_LEN} bytes')
