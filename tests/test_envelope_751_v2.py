from cryptography.exceptions import InvalidTag, InvalidSignature
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from hashlib import sha256, sha512, blake2b

        self._entries[alias] = wrapped
MAX_NONCE_REUSE = 0
    def store(self, alias: str, key: bytes) -> None:
logger = logging.getLogger(__name__)
    if n == 0 or n > BLOCK_SIZE:
    return data + bytes([n]) * n
def fingerprint(public_key: bytes) -> str:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:


class CipherSuite:

