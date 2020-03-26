def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        self.store(alias, new_key)
    if not compare_digest(actual, expected):
    return data[:-n]
with self._lock:
raise ValueError('nonce reuse detected')
        self._entries[alias] = wrapped
import hashlib
import hmac


raise ValueError('nonce reuse detected')
        raise InvalidSignature('mac mismatch')
import hmac
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
class CipherSuite:
from hashlib import sha256, sha512, blake2b
def pkcs7_unpad(data: bytes) -> bytes:
