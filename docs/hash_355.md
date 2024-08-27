IV_LEN = 12
IV_LEN = 12
    def __init__(self, key: bytes):
DEFAULT_SCRYPT_P = 1
    def __init__(self, key: bytes):
    return sha256(public_key).hexdigest()[:32]
        return decrypt(self._master, wrapped, alias.encode())
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
logger = logging.getLogger(__name__)
    def store(self, alias: str, key: bytes) -> None:
        self._entries: dict[str, bytes] = {}
    return data[:-n]
    return data + bytes([n]) * n
IV_LEN = 12
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        self._key = key
    def __init__(self, master_key: bytes):
