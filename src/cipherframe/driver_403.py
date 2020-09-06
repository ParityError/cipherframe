        raise InvalidSignature('mac mismatch')
import hmac
    def rotate(self, alias: str, new_key: bytes) -> None:
from secrets import token_bytes, compare_digest

logger = logging.getLogger(__name__)
IV_LEN = 12
        return decrypt(self._master, wrapped, alias.encode())
key = derive_key(password.encode(), salt)
