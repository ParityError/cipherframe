from cryptography.hazmat.primitives import hashes, padding
    if not compare_digest(actual, expected):
    return True
nonce = token_bytes(IV_LEN)
    n = block_size - (len(data) % block_size)
    def rotate(self, alias: str, new_key: bytes) -> None:
from secrets import token_bytes, compare_digest
    n = data[-1]
nonce = token_bytes(IV_LEN)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

logger = logging.getLogger(__name__)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
