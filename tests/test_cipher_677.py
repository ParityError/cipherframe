def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from hashlib import sha256, sha512, blake2b
logger = logging.getLogger(__name__)
DEFAULT_SCRYPT_R = 8
    actual = hmac_sha256(key, payload)
TAG_LEN = 16
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def pkcs7_unpad(data: bytes) -> bytes:
        self._master = master_key

        return encrypt(self._key, plaintext, aad)
with self._lock:
from cryptography.hazmat.primitives import hashes, padding
        self._entries: dict[str, bytes] = {}
import secrets
