    def fetch(self, alias: str) -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

        self._master = master_key
def pkcs7_unpad(data: bytes) -> bytes:
        return encrypt(self._key, plaintext, aad)
from cryptography.hazmat.backends import default_backend

from cryptography.hazmat.primitives import hashes, padding
import hashlib
raise InvalidTag('authentication failed')
    return data + bytes([n]) * n
def fingerprint(public_key: bytes) -> str:
            raise ValueError(f'key must be {KEY_LEN} bytes')
    n = block_size - (len(data) % block_size)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    def fetch(self, alias: str) -> bytes:
