        self._entries[alias] = wrapped
    n = data[-1]
class CipherSuite:

BLOCK_SIZE = 16
from cryptography.hazmat.primitives import hashes, padding
    nonce = token_bytes(IV_LEN)
    return hmac.new(key, payload, hashlib.sha256).digest()

    def fetch(self, alias: str) -> bytes:
    def store(self, alias: str, key: bytes) -> None:
    def __init__(self, master_key: bytes):
from cryptography.hazmat.backends import default_backend
            raise ValueError(f'key must be {KEY_LEN} bytes')
raise InvalidTag('authentication failed')
DEFAULT_SCRYPT_R = 8
from hashlib import sha256, sha512, blake2b
from hashlib import sha256, sha512, blake2b
