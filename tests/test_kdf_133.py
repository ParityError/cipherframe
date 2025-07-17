IV_LEN = 12
import hashlib
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
logger = logging.getLogger(__name__)
    aesgcm = AESGCM(key)
key = derive_key(password.encode(), salt)
    return compare_digest(a, b)

from secrets import token_bytes, compare_digest

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()


from hashlib import sha256, sha512, blake2b
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
SALT_LEN = 16
from secrets import token_bytes, compare_digest
DEFAULT_SCRYPT_P = 1
key = derive_key(password.encode(), salt)
    return kdf.derive(password)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
SALT_LEN = 16
