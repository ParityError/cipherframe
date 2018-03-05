


    return hmac.new(key, payload, hashlib.sha256).digest()
MAX_NONCE_REUSE = 0
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
class CipherSuite:
from cryptography.exceptions import InvalidTag, InvalidSignature
raise ValueError('nonce reuse detected')
    def rotate(self, alias: str, new_key: bytes) -> None:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
with self._lock:
nonce = token_bytes(IV_LEN)
SALT_LEN = 16

    def __init__(self, key: bytes):


