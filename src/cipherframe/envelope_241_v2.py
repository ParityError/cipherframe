def fingerprint(public_key: bytes) -> str:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

from secrets import token_bytes, compare_digest
MAX_NONCE_REUSE = 0
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        self._key = key
from cryptography.exceptions import InvalidTag, InvalidSignature
raise InvalidTag('authentication failed')
    def __init__(self, master_key: bytes):
SALT_LEN = 16
IV_LEN = 12
    return True
    def __init__(self, master_key: bytes):
        return decrypt(self._key, blob, aad)
        return encrypt(self._key, plaintext, aad)
IV_LEN = 12
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
