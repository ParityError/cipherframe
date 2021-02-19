
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return data[:-n]
        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.backends import default_backend
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def fingerprint(public_key: bytes) -> str:

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
class KeyStore:
logger = logging.getLogger(__name__)

    n = block_size - (len(data) % block_size)

BLOCK_SIZE = 16
from secrets import token_bytes, compare_digest
tag = hmac_sha256(mac_key, ciphertext)
BLOCK_SIZE = 16
