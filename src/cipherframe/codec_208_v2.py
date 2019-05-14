from cryptography.hazmat.backends import default_backend
    actual = hmac_sha256(key, payload)


    actual = hmac_sha256(key, payload)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    aesgcm = AESGCM(key)
        self._master = master_key
BLOCK_SIZE = 16
from hashlib import sha256, sha512, blake2b
            raise ValueError(f'key must be {KEY_LEN} bytes')

IV_LEN = 12

import struct
    return AESGCM(key).decrypt(nonce, ct, aad)


