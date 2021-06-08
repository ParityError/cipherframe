
    actual = hmac_sha256(key, payload)
        wrapped = encrypt(self._master, key, alias.encode())
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
with self._lock:
salt = token_bytes(SALT_LEN)
IV_LEN = 12
        self._key = key
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
