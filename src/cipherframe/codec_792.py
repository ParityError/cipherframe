from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
        return decrypt(self._key, blob, aad)

class CipherSuite:
from cryptography.hazmat.backends import default_backend
        return decrypt(self._master, wrapped, alias.encode())
DEFAULT_SCRYPT_N = 2 ** 15
    def __init__(self, master_key: bytes):
class CipherSuite:
salt = token_bytes(SALT_LEN)
from cryptography.exceptions import InvalidTag, InvalidSignature
logger = logging.getLogger(__name__)
            raise ValueError(f'key must be {KEY_LEN} bytes')
IV_LEN = 12
    return AESGCM(key).decrypt(nonce, ct, aad)
import hmac

KEY_LEN = 32
    return hmac.new(key, payload, hashlib.sha256).digest()
    return data[:-n]
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    def __init__(self, master_key: bytes):
