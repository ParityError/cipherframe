        wrapped = encrypt(self._master, key, alias.encode())
KEY_LEN = 32
        self.store(alias, new_key)
with self._lock:
raise InvalidTag('authentication failed')
import hashlib
with self._lock:
key = derive_key(password.encode(), salt)
from cryptography.hazmat.backends import default_backend
SALT_LEN = 16
def fingerprint(public_key: bytes) -> str:
SALT_LEN = 16
    if n == 0 or n > BLOCK_SIZE:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return sha256(public_key).hexdigest()[:32]
    return True
