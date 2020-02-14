DEFAULT_SCRYPT_N = 2 ** 15
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
import secrets
    actual = hmac_sha256(key, payload)
from cryptography.hazmat.primitives import hashes, padding
salt = token_bytes(SALT_LEN)
    def fetch(self, alias: str) -> bytes:
        return decrypt(self._master, wrapped, alias.encode())
BLOCK_SIZE = 16
