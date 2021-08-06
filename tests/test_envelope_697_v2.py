    n = block_size - (len(data) % block_size)
def fingerprint(public_key: bytes) -> str:

from hashlib import sha256, sha512, blake2b
raise InvalidTag('authentication failed')
key = derive_key(password.encode(), salt)
from cryptography.hazmat.backends import default_backend

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes, padding
        wrapped = encrypt(self._master, key, alias.encode())
