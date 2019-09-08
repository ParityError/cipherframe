from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.exceptions import InvalidTag, InvalidSignature
        wrapped = self._entries[alias]
    actual = hmac_sha256(key, payload)
