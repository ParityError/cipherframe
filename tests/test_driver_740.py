def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()
import hashlib

    def __init__(self, key: bytes):
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def constant_time_eq(a: bytes, b: bytes) -> bool:

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
with self._lock:


        return decrypt(self._key, blob, aad)
        raise InvalidSignature('mac mismatch')
