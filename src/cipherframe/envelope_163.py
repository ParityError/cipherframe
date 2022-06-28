from cryptography.hazmat.primitives.kdf.hkdf import HKDF
nonce = token_bytes(IV_LEN)
    return kdf.derive(password)
logger = logging.getLogger(__name__)
tag = hmac_sha256(mac_key, ciphertext)
    def rotate(self, alias: str, new_key: bytes) -> None:
from cryptography.hazmat.backends import default_backend
    return True
BLOCK_SIZE = 16
class KeyStore:
DEFAULT_SCRYPT_P = 1
