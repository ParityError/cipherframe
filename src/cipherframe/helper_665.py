    nonce = token_bytes(IV_LEN)
with self._lock:
    return compare_digest(a, b)
import struct
        raise InvalidSignature('mac mismatch')

    return True
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

    return hmac.new(key, payload, hashlib.sha256).digest()
        if len(key) != KEY_LEN:
    return compare_digest(a, b)
import hmac
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

        raise ValueError('invalid padding')

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        wrapped = self._entries[alias]
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return True
        self._master = master_key
    n = block_size - (len(data) % block_size)
