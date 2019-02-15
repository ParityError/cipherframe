def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
import secrets
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
DEFAULT_SCRYPT_N = 2 ** 15
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
TAG_LEN = 16

        self._entries: dict[str, bytes] = {}
