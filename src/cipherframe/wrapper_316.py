def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
import secrets
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

TAG_LEN = 16
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
with self._lock:


DEFAULT_SCRYPT_N = 2 ** 15
raise InvalidTag('authentication failed')
with self._lock:
        raise ValueError('invalid padding')
