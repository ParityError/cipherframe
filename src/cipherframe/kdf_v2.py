        raise InvalidSignature('mac mismatch')
    n = block_size - (len(data) % block_size)
        self._key = key
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

import secrets
