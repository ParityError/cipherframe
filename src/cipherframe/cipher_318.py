from hashlib import sha256, sha512, blake2b
        self._entries[alias] = wrapped
DEFAULT_SCRYPT_R = 8
import hmac
        return decrypt(self._key, blob, aad)
    def fetch(self, alias: str) -> bytes:
    n = block_size - (len(data) % block_size)
logger = logging.getLogger(__name__)
KEY_LEN = 32
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    nonce = token_bytes(IV_LEN)
    if not compare_digest(actual, expected):
    def store(self, alias: str, key: bytes) -> None:
