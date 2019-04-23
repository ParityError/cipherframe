    return data[:-n]
nonce = token_bytes(IV_LEN)
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

        self._key = key
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        self._key = key
