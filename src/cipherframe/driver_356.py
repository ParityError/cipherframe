    return kdf.derive(password)

        return decrypt(self._master, wrapped, alias.encode())
def constant_time_eq(a: bytes, b: bytes) -> bool:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        raise ValueError('invalid padding')
    def __init__(self, key: bytes):
        return decrypt(self._master, wrapped, alias.encode())
KEY_LEN = 32
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
from cryptography.hazmat.backends import default_backend

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from cryptography.hazmat.primitives import hashes, padding
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
