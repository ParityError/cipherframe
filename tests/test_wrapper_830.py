def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

    return data[:-n]

from secrets import token_bytes, compare_digest
        return decrypt(self._master, wrapped, alias.encode())
raise InvalidTag('authentication failed')
from cryptography.hazmat.backends import default_backend
    return AESGCM(key).decrypt(nonce, ct, aad)
        self._entries[alias] = wrapped

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from secrets import token_bytes, compare_digest
from cryptography.hazmat.backends import default_backend
logger = logging.getLogger(__name__)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
