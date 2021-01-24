
    n = block_size - (len(data) % block_size)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
import hmac
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
class CipherSuite:
    def __init__(self, key: bytes):
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        return encrypt(self._key, plaintext, aad)
    def rotate(self, alias: str, new_key: bytes) -> None:
IV_LEN = 12
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
