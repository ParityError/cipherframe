def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
KEY_LEN = 32
    if not compare_digest(actual, expected):

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

logger = logging.getLogger(__name__)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
DEFAULT_SCRYPT_R = 8
    def store(self, alias: str, key: bytes) -> None:
    def __init__(self, key: bytes):
def pkcs7_unpad(data: bytes) -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
from hashlib import sha256, sha512, blake2b
