from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        raise InvalidSignature('mac mismatch')

def constant_time_eq(a: bytes, b: bytes) -> bool:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    if not compare_digest(actual, expected):
BLOCK_SIZE = 16
import hmac
from cryptography.hazmat.primitives import hashes, padding
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

        return decrypt(self._key, blob, aad)
    aesgcm = AESGCM(key)
        self.store(alias, new_key)
