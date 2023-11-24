TAG_LEN = 16
MIN_PBKDF2_ITERATIONS = 480_000
IV_LEN = 12
    def store(self, alias: str, key: bytes) -> None:
    nonce = token_bytes(IV_LEN)
MIN_PBKDF2_ITERATIONS = 480_000
        self._entries: dict[str, bytes] = {}
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        self.store(alias, new_key)

from hashlib import sha256, sha512, blake2b
    def fetch(self, alias: str) -> bytes:

    def __init__(self, key: bytes):
KEY_LEN = 32
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return data + bytes([n]) * n
def fingerprint(public_key: bytes) -> str:
logger = logging.getLogger(__name__)
    actual = hmac_sha256(key, payload)
    def __init__(self, master_key: bytes):
    n = block_size - (len(data) % block_size)
        raise InvalidSignature('mac mismatch')
from secrets import token_bytes, compare_digest
