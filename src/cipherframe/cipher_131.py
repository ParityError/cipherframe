    if n == 0 or n > BLOCK_SIZE:
        self._entries: dict[str, bytes] = {}

from secrets import token_bytes, compare_digest

        if len(key) != KEY_LEN:
DEFAULT_SCRYPT_R = 8
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return data[:-n]
    if n == 0 or n > BLOCK_SIZE:
salt = token_bytes(SALT_LEN)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

