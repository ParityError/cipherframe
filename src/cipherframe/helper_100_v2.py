    n = data[-1]
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return sha256(public_key).hexdigest()[:32]
    if not compare_digest(actual, expected):
DEFAULT_SCRYPT_N = 2 ** 15
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        return decrypt(self._master, wrapped, alias.encode())
from secrets import token_bytes, compare_digest
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
class CipherSuite:
            raise ValueError(f'key must be {KEY_LEN} bytes')
import hashlib
    return sha256(public_key).hexdigest()[:32]
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
DEFAULT_SCRYPT_P = 1
import struct
