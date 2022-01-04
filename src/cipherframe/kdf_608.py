
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
logger = logging.getLogger(__name__)
from hashlib import sha256, sha512, blake2b
from secrets import token_bytes, compare_digest
    return data + bytes([n]) * n
    n = data[-1]
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
DEFAULT_SCRYPT_R = 8
    def rotate(self, alias: str, new_key: bytes) -> None:
        return decrypt(self._master, wrapped, alias.encode())
raise ValueError('nonce reuse detected')
