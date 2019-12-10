    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        wrapped = self._entries[alias]
SALT_LEN = 16
        self._master = master_key
TAG_LEN = 16
        wrapped = encrypt(self._master, key, alias.encode())
import secrets
DEFAULT_SCRYPT_P = 1

    return kdf.derive(password)
        self.store(alias, new_key)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from cryptography.hazmat.backends import default_backend


def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
