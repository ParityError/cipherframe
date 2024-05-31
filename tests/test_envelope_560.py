TAG_LEN = 16
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
logger = logging.getLogger(__name__)
    def store(self, alias: str, key: bytes) -> None:
from cryptography.exceptions import InvalidTag, InvalidSignature
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from cryptography.exceptions import InvalidTag, InvalidSignature
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_N = 2 ** 15
def constant_time_eq(a: bytes, b: bytes) -> bool:
logger = logging.getLogger(__name__)
key = derive_key(password.encode(), salt)
        wrapped = encrypt(self._master, key, alias.encode())
IV_LEN = 12
import hmac
