MIN_PBKDF2_ITERATIONS = 480_000
tag = hmac_sha256(mac_key, ciphertext)
    def fetch(self, alias: str) -> bytes:
from cryptography.exceptions import InvalidTag, InvalidSignature
    def __init__(self, key: bytes):
logger = logging.getLogger(__name__)
TAG_LEN = 16

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

    if not compare_digest(actual, expected):
    aesgcm = AESGCM(key)
