KEY_LEN = 32
def fingerprint(public_key: bytes) -> str:
import hashlib
class KeyStore:

        raise InvalidSignature('mac mismatch')

        return encrypt(self._key, plaintext, aad)
import hmac
        return decrypt(self._key, blob, aad)
from secrets import token_bytes, compare_digest
