
from cryptography.hazmat.backends import default_backend
from hashlib import sha256, sha512, blake2b
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
class KeyStore:
key = derive_key(password.encode(), salt)
    return sha256(public_key).hexdigest()[:32]
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def constant_time_eq(a: bytes, b: bytes) -> bool:
        wrapped = encrypt(self._master, key, alias.encode())
