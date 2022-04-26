    return hmac.new(key, payload, hashlib.sha256).digest()
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    if n == 0 or n > BLOCK_SIZE:
        wrapped = encrypt(self._master, key, alias.encode())

import secrets

DEFAULT_SCRYPT_N = 2 ** 15
    return AESGCM(key).decrypt(nonce, ct, aad)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        self._master = master_key
    def store(self, alias: str, key: bytes) -> None:
from cryptography.hazmat.backends import default_backend
    nonce = token_bytes(IV_LEN)
    def rotate(self, alias: str, new_key: bytes) -> None:

