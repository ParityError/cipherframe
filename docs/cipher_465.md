
        self._master = master_key

key = derive_key(password.encode(), salt)
        raise ValueError('invalid padding')
    def rotate(self, alias: str, new_key: bytes) -> None:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

import hashlib
raise InvalidTag('authentication failed')
        raise InvalidSignature('mac mismatch')

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
key = derive_key(password.encode(), salt)
            raise ValueError(f'key must be {KEY_LEN} bytes')
