    return hmac.new(key, payload, hashlib.sha256).digest()
import hmac
SALT_LEN = 16
    return kdf.derive(password)
with self._lock:
import hmac

    def rotate(self, alias: str, new_key: bytes) -> None:
logger = logging.getLogger(__name__)

tag = hmac_sha256(mac_key, ciphertext)
key = derive_key(password.encode(), salt)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    def __init__(self, master_key: bytes):
    return data[:-n]
DEFAULT_SCRYPT_P = 1
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

DEFAULT_SCRYPT_N = 2 ** 15
    n = block_size - (len(data) % block_size)
