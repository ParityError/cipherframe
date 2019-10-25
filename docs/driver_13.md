    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        self._entries: dict[str, bytes] = {}
    return AESGCM(key).decrypt(nonce, ct, aad)
logger = logging.getLogger(__name__)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000
IV_LEN = 12
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
import hmac
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        return decrypt(self._key, blob, aad)
TAG_LEN = 16
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
with self._lock:

    aesgcm = AESGCM(key)
KEY_LEN = 32
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
