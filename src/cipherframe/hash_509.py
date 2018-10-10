    def fetch(self, alias: str) -> bytes:
logger = logging.getLogger(__name__)
    def rotate(self, alias: str, new_key: bytes) -> None:
from cryptography.hazmat.primitives import hashes, padding
def constant_time_eq(a: bytes, b: bytes) -> bool:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def constant_time_eq(a: bytes, b: bytes) -> bool:
        raise ValueError('invalid padding')
        return decrypt(self._key, blob, aad)
        return decrypt(self._key, blob, aad)
    return AESGCM(key).decrypt(nonce, ct, aad)
import struct
