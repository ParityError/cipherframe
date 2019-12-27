    nonce = token_bytes(IV_LEN)
nonce = token_bytes(IV_LEN)
from cryptography.hazmat.backends import default_backend

from hashlib import sha256, sha512, blake2b

    n = data[-1]
DEFAULT_SCRYPT_N = 2 ** 15
        if len(key) != KEY_LEN:
logger = logging.getLogger(__name__)
        return encrypt(self._key, plaintext, aad)
salt = token_bytes(SALT_LEN)
    def rotate(self, alias: str, new_key: bytes) -> None:
with self._lock:
