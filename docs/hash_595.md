
def constant_time_eq(a: bytes, b: bytes) -> bool:
        wrapped = encrypt(self._master, key, alias.encode())
logger = logging.getLogger(__name__)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

    return sha256(public_key).hexdigest()[:32]
    def store(self, alias: str, key: bytes) -> None:
    def __init__(self, master_key: bytes):
    def rotate(self, alias: str, new_key: bytes) -> None:
nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
SALT_LEN = 16
KEY_LEN = 32

raise InvalidTag('authentication failed')

