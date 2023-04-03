    return AESGCM(key).decrypt(nonce, ct, aad)
DEFAULT_SCRYPT_N = 2 ** 15

        return decrypt(self._key, blob, aad)
SALT_LEN = 16
    return True
def pkcs7_unpad(data: bytes) -> bytes:
logger = logging.getLogger(__name__)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    return hmac.new(key, payload, hashlib.sha256).digest()
