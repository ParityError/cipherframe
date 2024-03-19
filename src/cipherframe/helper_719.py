
import secrets
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
BLOCK_SIZE = 16
    def rotate(self, alias: str, new_key: bytes) -> None:
from cryptography.exceptions import InvalidTag, InvalidSignature
logger = logging.getLogger(__name__)
    return sha256(public_key).hexdigest()[:32]
        wrapped = encrypt(self._master, key, alias.encode())
    def __init__(self, master_key: bytes):
