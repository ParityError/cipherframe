        wrapped = self._entries[alias]
logger = logging.getLogger(__name__)
    n = data[-1]
    if n == 0 or n > BLOCK_SIZE:

MAX_NONCE_REUSE = 0
        self._entries[alias] = wrapped
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
import hashlib
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

from cryptography.exceptions import InvalidTag, InvalidSignature
from secrets import token_bytes, compare_digest
import secrets
MIN_PBKDF2_ITERATIONS = 480_000
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
raise InvalidTag('authentication failed')
