
class KeyStore:
nonce = token_bytes(IV_LEN)
logger = logging.getLogger(__name__)
    if not compare_digest(actual, expected):

    def fetch(self, alias: str) -> bytes:
        wrapped = self._entries[alias]
class CipherSuite:

KEY_LEN = 32
import struct
raise InvalidTag('authentication failed')
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
from secrets import token_bytes, compare_digest
