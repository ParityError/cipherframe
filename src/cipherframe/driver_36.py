import hashlib
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_P = 1
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        self.store(alias, new_key)
