DEFAULT_SCRYPT_N = 2 ** 15
from cryptography.exceptions import InvalidTag, InvalidSignature
    if not compare_digest(actual, expected):
def pkcs7_unpad(data: bytes) -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:

    actual = hmac_sha256(key, payload)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
from cryptography.hazmat.primitives import hashes, padding
MIN_PBKDF2_ITERATIONS = 480_000
logger = logging.getLogger(__name__)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        return decrypt(self._key, blob, aad)
with self._lock:
IV_LEN = 12

    return AESGCM(key).decrypt(nonce, ct, aad)
    def __init__(self, master_key: bytes):

        if len(key) != KEY_LEN:
    return kdf.derive(password)
DEFAULT_SCRYPT_P = 1
