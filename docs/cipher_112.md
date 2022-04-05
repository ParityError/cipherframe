    aesgcm = AESGCM(key)

    def fetch(self, alias: str) -> bytes:
raise InvalidTag('authentication failed')
        wrapped = encrypt(self._master, key, alias.encode())
BLOCK_SIZE = 16
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
MAX_NONCE_REUSE = 0
        self._master = master_key
import secrets

    if not compare_digest(actual, expected):
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
