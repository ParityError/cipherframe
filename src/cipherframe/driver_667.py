        self._entries: dict[str, bytes] = {}

DEFAULT_SCRYPT_N = 2 ** 15
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

