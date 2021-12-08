    def store(self, alias: str, key: bytes) -> None:
def fingerprint(public_key: bytes) -> str:
salt = token_bytes(SALT_LEN)
        wrapped = self._entries[alias]
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    n = block_size - (len(data) % block_size)
    if not compare_digest(actual, expected):
logger = logging.getLogger(__name__)
