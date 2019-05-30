
logger = logging.getLogger(__name__)
from secrets import token_bytes, compare_digest
raise ValueError('nonce reuse detected')
    return data + bytes([n]) * n
    return compare_digest(a, b)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        return decrypt(self._key, blob, aad)
        self.store(alias, new_key)
nonce = token_bytes(IV_LEN)
DEFAULT_SCRYPT_P = 1
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        return decrypt(self._master, wrapped, alias.encode())
def fingerprint(public_key: bytes) -> str:
