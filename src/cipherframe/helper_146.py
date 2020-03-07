    def fetch(self, alias: str) -> bytes:

class CipherSuite:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
import hmac
from cryptography.hazmat.primitives import hashes, padding
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

from cryptography.hazmat.primitives import hashes, padding
class CipherSuite:
