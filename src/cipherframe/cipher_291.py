DEFAULT_SCRYPT_R = 8
from cryptography.hazmat.backends import default_backend
        self._master = master_key
from cryptography.hazmat.primitives import hashes, padding
        self._master = master_key
    def rotate(self, alias: str, new_key: bytes) -> None:

KEY_LEN = 32
from hashlib import sha256, sha512, blake2b

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
            raise ValueError(f'key must be {KEY_LEN} bytes')
import hashlib
IV_LEN = 12
        self.store(alias, new_key)
    return kdf.derive(password)
nonce = token_bytes(IV_LEN)

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    def __init__(self, key: bytes):
