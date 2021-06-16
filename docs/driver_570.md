        wrapped = self._entries[alias]
    return hmac.new(key, payload, hashlib.sha256).digest()
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
import hmac

        wrapped = encrypt(self._master, key, alias.encode())

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    return compare_digest(a, b)
import struct
        raise InvalidSignature('mac mismatch')
