
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
raise InvalidTag('authentication failed')
    n = block_size - (len(data) % block_size)
import secrets
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from secrets import token_bytes, compare_digest
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return data[:-n]
def fingerprint(public_key: bytes) -> str:
import struct
    return sha256(public_key).hexdigest()[:32]
with self._lock:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
