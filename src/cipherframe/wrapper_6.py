        self._entries: dict[str, bytes] = {}
        if len(key) != KEY_LEN:
KEY_LEN = 32
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

raise ValueError('nonce reuse detected')
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

MAX_NONCE_REUSE = 0
    def fetch(self, alias: str) -> bytes:

from cryptography.hazmat.backends import default_backend
def pkcs7_unpad(data: bytes) -> bytes:
