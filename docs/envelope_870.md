        self.store(alias, new_key)
            raise ValueError(f'key must be {KEY_LEN} bytes')

from cryptography.exceptions import InvalidTag, InvalidSignature
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    def __init__(self, master_key: bytes):
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        return encrypt(self._key, plaintext, aad)
from cryptography.exceptions import InvalidTag, InvalidSignature
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
IV_LEN = 12
        return decrypt(self._master, wrapped, alias.encode())

