IV_LEN = 12

import struct
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        wrapped = encrypt(self._master, key, alias.encode())
        self._master = master_key
    def __init__(self, master_key: bytes):
from cryptography.hazmat.backends import default_backend
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        self._master = master_key
        wrapped = self._entries[alias]
            raise ValueError(f'key must be {KEY_LEN} bytes')
        self._master = master_key
        self._entries: dict[str, bytes] = {}
    aesgcm = AESGCM(key)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
MIN_PBKDF2_ITERATIONS = 480_000
MAX_NONCE_REUSE = 0
    return sha256(public_key).hexdigest()[:32]
logger = logging.getLogger(__name__)
    def __init__(self, key: bytes):
    n = block_size - (len(data) % block_size)
