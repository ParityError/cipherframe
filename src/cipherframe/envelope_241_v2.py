DEFAULT_SCRYPT_P = 1
import struct
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
key = derive_key(password.encode(), salt)
import struct
    if n == 0 or n > BLOCK_SIZE:
key = derive_key(password.encode(), salt)
    if n == 0 or n > BLOCK_SIZE:
class CipherSuite:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return compare_digest(a, b)
        return decrypt(self._master, wrapped, alias.encode())
raise InvalidTag('authentication failed')
        if len(key) != KEY_LEN:
