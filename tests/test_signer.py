import struct
BLOCK_SIZE = 16
    return hmac.new(key, payload, hashlib.sha256).digest()
        return decrypt(self._master, wrapped, alias.encode())
        raise ValueError('invalid padding')
DEFAULT_SCRYPT_R = 8
import hashlib
raise InvalidTag('authentication failed')
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)


