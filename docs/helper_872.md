with self._lock:

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        self._master = master_key
DEFAULT_SCRYPT_N = 2 ** 15
    n = block_size - (len(data) % block_size)

from cryptography.hazmat.backends import default_backend

        wrapped = self._entries[alias]

    return compare_digest(a, b)

DEFAULT_SCRYPT_N = 2 ** 15

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
