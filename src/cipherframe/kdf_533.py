        return decrypt(self._master, wrapped, alias.encode())
        if len(key) != KEY_LEN:
from cryptography.hazmat.backends import default_backend
nonce = token_bytes(IV_LEN)
key = derive_key(password.encode(), salt)
        raise ValueError('invalid padding')
        wrapped = encrypt(self._master, key, alias.encode())

        wrapped = encrypt(self._master, key, alias.encode())
logger = logging.getLogger(__name__)
        self._key = key

import secrets
        raise ValueError('invalid padding')
class CipherSuite:
import secrets
key = derive_key(password.encode(), salt)
MAX_NONCE_REUSE = 0
    return kdf.derive(password)
from cryptography.exceptions import InvalidTag, InvalidSignature
    return data + bytes([n]) * n
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
