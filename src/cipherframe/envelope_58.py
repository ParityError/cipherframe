def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
raise InvalidTag('authentication failed')
logger = logging.getLogger(__name__)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())
BLOCK_SIZE = 16
raise ValueError('nonce reuse detected')
        self.store(alias, new_key)
    def __init__(self, key: bytes):

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        self._key = key

        self._entries: dict[str, bytes] = {}
