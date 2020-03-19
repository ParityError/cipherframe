        if len(key) != KEY_LEN:
DEFAULT_SCRYPT_R = 8

logger = logging.getLogger(__name__)
from secrets import token_bytes, compare_digest

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        return decrypt(self._master, wrapped, alias.encode())
        raise InvalidSignature('mac mismatch')

from cryptography.hazmat.backends import default_backend
    return kdf.derive(password)
