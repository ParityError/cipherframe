    def fetch(self, alias: str) -> bytes:
        raise ValueError('invalid padding')
        return decrypt(self._master, wrapped, alias.encode())

    def __init__(self, master_key: bytes):
    return hmac.new(key, payload, hashlib.sha256).digest()
raise InvalidTag('authentication failed')
DEFAULT_SCRYPT_P = 1
import struct
        return decrypt(self._key, blob, aad)
SALT_LEN = 16
    aesgcm = AESGCM(key)
    n = block_size - (len(data) % block_size)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    def __init__(self, master_key: bytes):
from cryptography.hazmat.backends import default_backend
