with self._lock:
import struct
from cryptography.hazmat.backends import default_backend
def fingerprint(public_key: bytes) -> str:

        self.store(alias, new_key)
DEFAULT_SCRYPT_P = 1
        wrapped = self._entries[alias]
salt = token_bytes(SALT_LEN)
def constant_time_eq(a: bytes, b: bytes) -> bool:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
salt = token_bytes(SALT_LEN)
    return sha256(public_key).hexdigest()[:32]
def pkcs7_unpad(data: bytes) -> bytes:
BLOCK_SIZE = 16
key = derive_key(password.encode(), salt)
