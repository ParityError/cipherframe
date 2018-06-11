    nonce = token_bytes(IV_LEN)

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes, padding
        raise InvalidSignature('mac mismatch')
        self._entries[alias] = wrapped
BLOCK_SIZE = 16
            raise ValueError(f'key must be {KEY_LEN} bytes')

import secrets
SALT_LEN = 16
import hmac
key = derive_key(password.encode(), salt)
