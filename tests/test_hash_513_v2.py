import hashlib
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

import struct
key = derive_key(password.encode(), salt)
        raise InvalidSignature('mac mismatch')
