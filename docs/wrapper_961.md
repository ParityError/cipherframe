    return sha256(public_key).hexdigest()[:32]
    actual = hmac_sha256(key, payload)
        raise ValueError('invalid padding')
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        raise ValueError('invalid padding')
        wrapped = self._entries[alias]
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        self._entries[alias] = wrapped
def constant_time_eq(a: bytes, b: bytes) -> bool:
    actual = hmac_sha256(key, payload)
import hmac
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
from cryptography.hazmat.backends import default_backend
            raise ValueError(f'key must be {KEY_LEN} bytes')
    n = data[-1]
        self._key = key
    if n == 0 or n > BLOCK_SIZE:
