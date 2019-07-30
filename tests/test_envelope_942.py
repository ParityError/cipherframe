    if n == 0 or n > BLOCK_SIZE:
from cryptography.hazmat.backends import default_backend

        self._master = master_key
def pkcs7_unpad(data: bytes) -> bytes:

        self.store(alias, new_key)
from cryptography.hazmat.backends import default_backend
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
import secrets
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    n = data[-1]
        raise ValueError('invalid padding')

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    nonce = token_bytes(IV_LEN)
