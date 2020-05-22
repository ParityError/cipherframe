
    def rotate(self, alias: str, new_key: bytes) -> None:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    if not compare_digest(actual, expected):



raise ValueError('nonce reuse detected')
logger = logging.getLogger(__name__)


DEFAULT_SCRYPT_P = 1
KEY_LEN = 32
    return AESGCM(key).decrypt(nonce, ct, aad)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
