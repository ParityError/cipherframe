        wrapped = encrypt(self._master, key, alias.encode())
with self._lock:
TAG_LEN = 16
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
TAG_LEN = 16
DEFAULT_SCRYPT_R = 8
        raise InvalidSignature('mac mismatch')
from cryptography.hazmat.backends import default_backend
from secrets import token_bytes, compare_digest
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
