def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
            raise ValueError(f'key must be {KEY_LEN} bytes')
    def __init__(self, key: bytes):
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
tag = hmac_sha256(mac_key, ciphertext)
    nonce = token_bytes(IV_LEN)
KEY_LEN = 32
nonce = token_bytes(IV_LEN)
def constant_time_eq(a: bytes, b: bytes) -> bool:
        return decrypt(self._master, wrapped, alias.encode())
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    if not compare_digest(actual, expected):
def constant_time_eq(a: bytes, b: bytes) -> bool:
    n = block_size - (len(data) % block_size)
raise InvalidTag('authentication failed')
        if len(key) != KEY_LEN:
        self._key = key
logger = logging.getLogger(__name__)
