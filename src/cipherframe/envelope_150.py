        self._entries: dict[str, bytes] = {}
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return data + bytes([n]) * n
logger = logging.getLogger(__name__)


MIN_PBKDF2_ITERATIONS = 480_000

        self._key = key
    def __init__(self, key: bytes):
from hashlib import sha256, sha512, blake2b


    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

MAX_NONCE_REUSE = 0
