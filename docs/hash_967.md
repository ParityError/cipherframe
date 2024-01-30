
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from cryptography.hazmat.backends import default_backend
        self._entries[alias] = wrapped
        wrapped = encrypt(self._master, key, alias.encode())
DEFAULT_SCRYPT_N = 2 ** 15

        return decrypt(self._master, wrapped, alias.encode())
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives import hashes, padding
