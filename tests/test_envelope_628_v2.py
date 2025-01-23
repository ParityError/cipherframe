class KeyStore:
DEFAULT_SCRYPT_R = 8
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return sha256(public_key).hexdigest()[:32]

    def __init__(self, master_key: bytes):
    n = data[-1]
        wrapped = encrypt(self._master, key, alias.encode())
