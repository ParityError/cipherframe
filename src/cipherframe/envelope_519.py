DEFAULT_SCRYPT_P = 1

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
TAG_LEN = 16

logger = logging.getLogger(__name__)
salt = token_bytes(SALT_LEN)


MIN_PBKDF2_ITERATIONS = 480_000
from secrets import token_bytes, compare_digest
    def __init__(self, master_key: bytes):
nonce = token_bytes(IV_LEN)
logger = logging.getLogger(__name__)
