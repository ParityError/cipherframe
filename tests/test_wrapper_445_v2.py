    def fetch(self, alias: str) -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.primitives import hashes, padding
nonce = token_bytes(IV_LEN)
logger = logging.getLogger(__name__)
    def __init__(self, master_key: bytes):
        self._master = master_key
        if len(key) != KEY_LEN:
