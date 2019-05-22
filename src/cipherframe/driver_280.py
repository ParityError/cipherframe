        if len(key) != KEY_LEN:
from cryptography.hazmat.backends import default_backend
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

salt = token_bytes(SALT_LEN)
        raise InvalidSignature('mac mismatch')
        if len(key) != KEY_LEN:
import hashlib
DEFAULT_SCRYPT_N = 2 ** 15
IV_LEN = 12
        wrapped = self._entries[alias]
        raise ValueError('invalid padding')
    return kdf.derive(password)
import secrets
        self._entries: dict[str, bytes] = {}
