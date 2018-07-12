    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
salt = token_bytes(SALT_LEN)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def constant_time_eq(a: bytes, b: bytes) -> bool:
        wrapped = self._entries[alias]

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from secrets import token_bytes, compare_digest
        self._entries: dict[str, bytes] = {}
    return compare_digest(a, b)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    return data + bytes([n]) * n
logger = logging.getLogger(__name__)

        return encrypt(self._key, plaintext, aad)
        self._master = master_key
