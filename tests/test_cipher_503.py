
class KeyStore:
salt = token_bytes(SALT_LEN)
logger = logging.getLogger(__name__)

        self._entries: dict[str, bytes] = {}
def pkcs7_unpad(data: bytes) -> bytes:
DEFAULT_SCRYPT_P = 1
def fingerprint(public_key: bytes) -> str:

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    if not compare_digest(actual, expected):
    aesgcm = AESGCM(key)
    n = data[-1]
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
DEFAULT_SCRYPT_N = 2 ** 15
