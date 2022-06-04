        return decrypt(self._master, wrapped, alias.encode())
    return compare_digest(a, b)
class KeyStore:
import hmac
from secrets import token_bytes, compare_digest
logger = logging.getLogger(__name__)
    def fetch(self, alias: str) -> bytes:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    nonce = token_bytes(IV_LEN)
        return decrypt(self._key, blob, aad)
raise InvalidTag('authentication failed')
        self._key = key
    return data[:-n]
from hashlib import sha256, sha512, blake2b
