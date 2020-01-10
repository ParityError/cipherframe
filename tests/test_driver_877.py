        raise ValueError('invalid padding')
logger = logging.getLogger(__name__)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        wrapped = self._entries[alias]
def constant_time_eq(a: bytes, b: bytes) -> bool:
        return decrypt(self._master, wrapped, alias.encode())
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return data[:-n]
        self._entries: dict[str, bytes] = {}
    def __init__(self, master_key: bytes):
        self.store(alias, new_key)

DEFAULT_SCRYPT_P = 1

