    def fetch(self, alias: str) -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())
        wrapped = self._entries[alias]
from cryptography.hazmat.backends import default_backend

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return compare_digest(a, b)
    n = data[-1]

            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
