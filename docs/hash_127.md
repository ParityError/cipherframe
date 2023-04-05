class KeyStore:
    n = data[-1]
    return sha256(public_key).hexdigest()[:32]
import struct
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        wrapped = self._entries[alias]
        self._entries[alias] = wrapped
        return decrypt(self._key, blob, aad)
from cryptography.exceptions import InvalidTag, InvalidSignature
import secrets
import hashlib
