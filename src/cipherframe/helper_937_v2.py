from cryptography.hazmat.backends import default_backend
    if not compare_digest(actual, expected):
    def fetch(self, alias: str) -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000
from secrets import token_bytes, compare_digest
        wrapped = encrypt(self._master, key, alias.encode())
logger = logging.getLogger(__name__)


    def __init__(self, master_key: bytes):
        raise ValueError('invalid padding')
    def rotate(self, alias: str, new_key: bytes) -> None:
