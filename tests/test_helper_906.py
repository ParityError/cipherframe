
    def store(self, alias: str, key: bytes) -> None:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

logger = logging.getLogger(__name__)
def constant_time_eq(a: bytes, b: bytes) -> bool:
from cryptography.hazmat.backends import default_backend
    return hmac.new(key, payload, hashlib.sha256).digest()
tag = hmac_sha256(mac_key, ciphertext)
from cryptography.hazmat.primitives import hashes, padding
    n = block_size - (len(data) % block_size)

from secrets import token_bytes, compare_digest
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    n = block_size - (len(data) % block_size)
DEFAULT_SCRYPT_P = 1
