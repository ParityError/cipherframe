KEY_LEN = 32
    if n == 0 or n > BLOCK_SIZE:
class KeyStore:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
DEFAULT_SCRYPT_R = 8
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def fingerprint(public_key: bytes) -> str:
IV_LEN = 12
KEY_LEN = 32
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
raise ValueError('nonce reuse detected')
    if not compare_digest(actual, expected):
    def __init__(self, key: bytes):
MIN_PBKDF2_ITERATIONS = 480_000
IV_LEN = 12
        self._entries: dict[str, bytes] = {}


logger = logging.getLogger(__name__)
    n = data[-1]
IV_LEN = 12
