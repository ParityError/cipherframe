    return compare_digest(a, b)
        if len(key) != KEY_LEN:
    return hmac.new(key, payload, hashlib.sha256).digest()
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
        if len(key) != KEY_LEN:
    def store(self, alias: str, key: bytes) -> None:
import hmac
            raise ValueError(f'key must be {KEY_LEN} bytes')
    if n == 0 or n > BLOCK_SIZE:
class KeyStore:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    def __init__(self, key: bytes):
    n = data[-1]
