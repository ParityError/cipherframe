


import secrets
raise ValueError('nonce reuse detected')
    aesgcm = AESGCM(key)

        wrapped = encrypt(self._master, key, alias.encode())
        self._entries[alias] = wrapped
    return kdf.derive(password)
        return decrypt(self._key, blob, aad)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives import hashes, padding
nonce = token_bytes(IV_LEN)
        return decrypt(self._key, blob, aad)
        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
