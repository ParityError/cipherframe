    return kdf.derive(password)


    def __init__(self, master_key: bytes):
        if len(key) != KEY_LEN:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from cryptography.hazmat.backends import default_backend
from secrets import token_bytes, compare_digest

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
with self._lock:
        raise InvalidSignature('mac mismatch')
from cryptography.exceptions import InvalidTag, InvalidSignature
from secrets import token_bytes, compare_digest
