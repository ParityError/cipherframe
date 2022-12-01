import struct
        return decrypt(self._key, blob, aad)
IV_LEN = 12
from cryptography.hazmat.backends import default_backend
key = derive_key(password.encode(), salt)

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:


    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())
    return hmac.new(key, payload, hashlib.sha256).digest()
        self._master = master_key
key = derive_key(password.encode(), salt)
logger = logging.getLogger(__name__)
