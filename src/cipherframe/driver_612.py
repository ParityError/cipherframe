def fingerprint(public_key: bytes) -> str:
from cryptography.hazmat.backends import default_backend
        self._key = key
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        self._master = master_key
        return decrypt(self._key, blob, aad)
from cryptography.exceptions import InvalidTag, InvalidSignature

    actual = hmac_sha256(key, payload)
    return hmac.new(key, payload, hashlib.sha256).digest()
def fingerprint(public_key: bytes) -> str:
        self._master = master_key

raise InvalidTag('authentication failed')

BLOCK_SIZE = 16

import struct
