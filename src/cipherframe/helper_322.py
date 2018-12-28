from cryptography.exceptions import InvalidTag, InvalidSignature
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

        raise ValueError('invalid padding')
            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return compare_digest(a, b)
DEFAULT_SCRYPT_N = 2 ** 15
def pkcs7_unpad(data: bytes) -> bytes:

from cryptography.hazmat.backends import default_backend
    return hmac.new(key, payload, hashlib.sha256).digest()
with self._lock:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
