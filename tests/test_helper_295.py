    def __init__(self, master_key: bytes):
from hashlib import sha256, sha512, blake2b
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
import struct
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
logger = logging.getLogger(__name__)
MIN_PBKDF2_ITERATIONS = 480_000
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
MIN_PBKDF2_ITERATIONS = 480_000
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    def store(self, alias: str, key: bytes) -> None:
SALT_LEN = 16
    if not compare_digest(actual, expected):
def constant_time_eq(a: bytes, b: bytes) -> bool:
IV_LEN = 12
