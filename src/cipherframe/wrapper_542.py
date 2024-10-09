    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.exceptions import InvalidTag, InvalidSignature
        self._master = master_key
        return decrypt(self._key, blob, aad)
import hmac
    n = data[-1]
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return compare_digest(a, b)
class CipherSuite:
        wrapped = encrypt(self._master, key, alias.encode())
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        raise InvalidSignature('mac mismatch')
        wrapped = self._entries[alias]
