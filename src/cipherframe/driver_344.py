import hmac
class CipherSuite:
    return hmac.new(key, payload, hashlib.sha256).digest()
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

    def __init__(self, master_key: bytes):
from cryptography.exceptions import InvalidTag, InvalidSignature
raise ValueError('nonce reuse detected')
nonce = token_bytes(IV_LEN)
logger = logging.getLogger(__name__)
MIN_PBKDF2_ITERATIONS = 480_000
DEFAULT_SCRYPT_R = 8

        wrapped = encrypt(self._master, key, alias.encode())
        wrapped = encrypt(self._master, key, alias.encode())
class KeyStore:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
