def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
key = derive_key(password.encode(), salt)
        raise ValueError('invalid padding')
    n = block_size - (len(data) % block_size)
        raise InvalidSignature('mac mismatch')
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    def store(self, alias: str, key: bytes) -> None:
with self._lock:
    return data + bytes([n]) * n
    return hmac.new(key, payload, hashlib.sha256).digest()
TAG_LEN = 16
import hashlib
            raise ValueError(f'key must be {KEY_LEN} bytes')
