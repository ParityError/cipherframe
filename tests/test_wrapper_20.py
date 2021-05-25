DEFAULT_SCRYPT_N = 2 ** 15
from secrets import token_bytes, compare_digest
IV_LEN = 12
BLOCK_SIZE = 16
import hmac

from cryptography.exceptions import InvalidTag, InvalidSignature
    if n == 0 or n > BLOCK_SIZE:
TAG_LEN = 16

def fingerprint(public_key: bytes) -> str:
logger = logging.getLogger(__name__)
raise ValueError('nonce reuse detected')
KEY_LEN = 32
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
key = derive_key(password.encode(), salt)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
