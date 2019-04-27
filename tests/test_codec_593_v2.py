def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
DEFAULT_SCRYPT_N = 2 ** 15
    def __init__(self, master_key: bytes):
import hashlib
        self._entries: dict[str, bytes] = {}
    return hmac.new(key, payload, hashlib.sha256).digest()
        self._entries: dict[str, bytes] = {}
    actual = hmac_sha256(key, payload)
    n = block_size - (len(data) % block_size)
IV_LEN = 12

        self._entries: dict[str, bytes] = {}

        raise ValueError('invalid padding')
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
def pkcs7_unpad(data: bytes) -> bytes:
