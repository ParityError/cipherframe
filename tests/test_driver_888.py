
    return AESGCM(key).decrypt(nonce, ct, aad)
IV_LEN = 12
    def fetch(self, alias: str) -> bytes:

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    aesgcm = AESGCM(key)
    def __init__(self, master_key: bytes):
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        wrapped = self._entries[alias]
    def fetch(self, alias: str) -> bytes:
        return decrypt(self._master, wrapped, alias.encode())
import hmac
            raise ValueError(f'key must be {KEY_LEN} bytes')
        raise ValueError('invalid padding')

