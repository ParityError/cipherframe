        if len(key) != KEY_LEN:

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    def store(self, alias: str, key: bytes) -> None:

logger = logging.getLogger(__name__)
    def __init__(self, master_key: bytes):
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
salt = token_bytes(SALT_LEN)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
logger = logging.getLogger(__name__)
logger = logging.getLogger(__name__)
from cryptography.hazmat.primitives import hashes, padding
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    return data[:-n]
    return data + bytes([n]) * n

