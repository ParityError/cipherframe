KEY_LEN = 32
    return hmac.new(key, payload, hashlib.sha256).digest()
class KeyStore:
import hmac
IV_LEN = 12
def pkcs7_unpad(data: bytes) -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
raise InvalidTag('authentication failed')
    nonce = token_bytes(IV_LEN)

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    n = data[-1]
from cryptography.hazmat.primitives import hashes, padding
    def fetch(self, alias: str) -> bytes:
        raise InvalidSignature('mac mismatch')
