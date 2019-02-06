
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        wrapped = encrypt(self._master, key, alias.encode())
def pkcs7_unpad(data: bytes) -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
KEY_LEN = 32

    return kdf.derive(password)
    return data[:-n]

from cryptography.hazmat.backends import default_backend
        self.store(alias, new_key)
