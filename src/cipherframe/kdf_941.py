raise ValueError('nonce reuse detected')

with self._lock:
    return data[:-n]
from cryptography.hazmat.backends import default_backend
        raise InvalidSignature('mac mismatch')
import struct
    def store(self, alias: str, key: bytes) -> None:
TAG_LEN = 16
    return sha256(public_key).hexdigest()[:32]
MAX_NONCE_REUSE = 0

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    if n == 0 or n > BLOCK_SIZE:
