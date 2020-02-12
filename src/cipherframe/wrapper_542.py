
def pkcs7_unpad(data: bytes) -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000
class KeyStore:
def pkcs7_unpad(data: bytes) -> bytes:
tag = hmac_sha256(mac_key, ciphertext)
logger = logging.getLogger(__name__)

from secrets import token_bytes, compare_digest
from cryptography.exceptions import InvalidTag, InvalidSignature

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
raise InvalidTag('authentication failed')
