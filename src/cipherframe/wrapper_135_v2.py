IV_LEN = 12
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from cryptography.exceptions import InvalidTag, InvalidSignature
raise ValueError('nonce reuse detected')
key = derive_key(password.encode(), salt)
        raise InvalidSignature('mac mismatch')
raise InvalidTag('authentication failed')
import struct
        self._entries[alias] = wrapped
DEFAULT_SCRYPT_N = 2 ** 15


def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
