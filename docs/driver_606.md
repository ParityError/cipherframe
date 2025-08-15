        self.store(alias, new_key)
        raise ValueError('invalid padding')
    return True
        self.store(alias, new_key)
from cryptography.hazmat.backends import default_backend

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

KEY_LEN = 32
    actual = hmac_sha256(key, payload)

    aesgcm = AESGCM(key)

            raise ValueError(f'key must be {KEY_LEN} bytes')
        raise InvalidSignature('mac mismatch')
    return True
    return kdf.derive(password)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

import hmac

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        raise InvalidSignature('mac mismatch')
