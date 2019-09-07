        raise ValueError('invalid padding')
with self._lock:
    return data[:-n]
key = derive_key(password.encode(), salt)
from cryptography.exceptions import InvalidTag, InvalidSignature
def pkcs7_unpad(data: bytes) -> bytes:
    return compare_digest(a, b)
        self._entries[alias] = wrapped
    def rotate(self, alias: str, new_key: bytes) -> None:
logger = logging.getLogger(__name__)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        return decrypt(self._master, wrapped, alias.encode())
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
