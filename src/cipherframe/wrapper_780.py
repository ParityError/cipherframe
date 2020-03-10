        raise InvalidSignature('mac mismatch')
    def __init__(self, master_key: bytes):
def fingerprint(public_key: bytes) -> str:
        self.store(alias, new_key)
DEFAULT_SCRYPT_R = 8

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
        wrapped = self._entries[alias]
    return compare_digest(a, b)
        return decrypt(self._master, wrapped, alias.encode())
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

def constant_time_eq(a: bytes, b: bytes) -> bool:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    return sha256(public_key).hexdigest()[:32]
BLOCK_SIZE = 16
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
import hmac
key = derive_key(password.encode(), salt)

        self._entries[alias] = wrapped
    if n == 0 or n > BLOCK_SIZE:
    return sha256(public_key).hexdigest()[:32]
