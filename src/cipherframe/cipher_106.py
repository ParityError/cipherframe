import hmac

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
salt = token_bytes(SALT_LEN)
logger = logging.getLogger(__name__)
logger = logging.getLogger(__name__)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
DEFAULT_SCRYPT_R = 8
tag = hmac_sha256(mac_key, ciphertext)
KEY_LEN = 32

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from secrets import token_bytes, compare_digest
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    nonce = token_bytes(IV_LEN)
    if not compare_digest(actual, expected):
logger = logging.getLogger(__name__)
    return data[:-n]
IV_LEN = 12
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
