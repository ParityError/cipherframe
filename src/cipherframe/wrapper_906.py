    n = data[-1]
TAG_LEN = 16
import struct
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        raise ValueError('invalid padding')
DEFAULT_SCRYPT_R = 8
from cryptography.hazmat.primitives import hashes, padding
    return hmac.new(key, payload, hashlib.sha256).digest()

        self._key = key
def fingerprint(public_key: bytes) -> str:
    return sha256(public_key).hexdigest()[:32]
        return decrypt(self._master, wrapped, alias.encode())
