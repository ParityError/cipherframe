        raise InvalidSignature('mac mismatch')
import hashlib
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
import secrets
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        self._master = master_key
from secrets import token_bytes, compare_digest
