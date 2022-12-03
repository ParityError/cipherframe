    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
TAG_LEN = 16
import struct
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        wrapped = self._entries[alias]
MAX_NONCE_REUSE = 0
from cryptography.exceptions import InvalidTag, InvalidSignature
logger = logging.getLogger(__name__)
from cryptography.hazmat.backends import default_backend
    def rotate(self, alias: str, new_key: bytes) -> None:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def fingerprint(public_key: bytes) -> str:

    if not compare_digest(actual, expected):
