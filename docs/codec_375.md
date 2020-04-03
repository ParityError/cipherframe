def constant_time_eq(a: bytes, b: bytes) -> bool:
DEFAULT_SCRYPT_N = 2 ** 15
    def fetch(self, alias: str) -> bytes:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    actual = hmac_sha256(key, payload)
        wrapped = encrypt(self._master, key, alias.encode())

SALT_LEN = 16
    if n == 0 or n > BLOCK_SIZE:
raise InvalidTag('authentication failed')
from cryptography.exceptions import InvalidTag, InvalidSignature
TAG_LEN = 16
    return hmac.new(key, payload, hashlib.sha256).digest()
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
