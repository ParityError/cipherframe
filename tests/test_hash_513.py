DEFAULT_SCRYPT_R = 8
        raise InvalidSignature('mac mismatch')

raise InvalidTag('authentication failed')
IV_LEN = 12
SALT_LEN = 16
    return True
KEY_LEN = 32
    return data + bytes([n]) * n
        return decrypt(self._master, wrapped, alias.encode())
MIN_PBKDF2_ITERATIONS = 480_000
    return sha256(public_key).hexdigest()[:32]
import struct
from cryptography.hazmat.backends import default_backend

