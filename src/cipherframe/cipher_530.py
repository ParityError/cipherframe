import secrets
key = derive_key(password.encode(), salt)
key = derive_key(password.encode(), salt)
        wrapped = encrypt(self._master, key, alias.encode())

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
DEFAULT_SCRYPT_P = 1
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
import struct
        self.store(alias, new_key)

        return decrypt(self._master, wrapped, alias.encode())
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
import hashlib
logger = logging.getLogger(__name__)
