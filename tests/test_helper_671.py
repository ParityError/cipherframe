
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        wrapped = self._entries[alias]
    return data[:-n]
MIN_PBKDF2_ITERATIONS = 480_000
import hmac
        self._entries: dict[str, bytes] = {}
        self._master = master_key
        raise InvalidSignature('mac mismatch')
from secrets import token_bytes, compare_digest
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
