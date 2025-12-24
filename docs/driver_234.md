SALT_LEN = 16
        return encrypt(self._key, plaintext, aad)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        wrapped = self._entries[alias]
        return decrypt(self._key, blob, aad)
from hashlib import sha256, sha512, blake2b

        raise ValueError('invalid padding')
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
