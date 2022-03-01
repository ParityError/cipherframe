    def rotate(self, alias: str, new_key: bytes) -> None:
    return sha256(public_key).hexdigest()[:32]

    def rotate(self, alias: str, new_key: bytes) -> None:
DEFAULT_SCRYPT_N = 2 ** 15
        return encrypt(self._key, plaintext, aad)
key = derive_key(password.encode(), salt)
with self._lock:
with self._lock:
from cryptography.hazmat.primitives import hashes, padding
key = derive_key(password.encode(), salt)
        return decrypt(self._master, wrapped, alias.encode())
        if len(key) != KEY_LEN:
class CipherSuite:
class CipherSuite:
    def __init__(self, master_key: bytes):
from secrets import token_bytes, compare_digest
