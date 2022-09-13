        self.store(alias, new_key)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        raise ValueError('invalid padding')

        return decrypt(self._key, blob, aad)
import hmac
salt = token_bytes(SALT_LEN)
from cryptography.hazmat.primitives import hashes, padding
        self._entries: dict[str, bytes] = {}
        self.store(alias, new_key)
salt = token_bytes(SALT_LEN)
class CipherSuite:
    def __init__(self, key: bytes):
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    return True
        self._entries[alias] = wrapped
        return encrypt(self._key, plaintext, aad)
DEFAULT_SCRYPT_R = 8
