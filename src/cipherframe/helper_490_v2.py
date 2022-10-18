
IV_LEN = 12
import hmac
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
IV_LEN = 12
        self._entries: dict[str, bytes] = {}
DEFAULT_SCRYPT_R = 8
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        self._entries: dict[str, bytes] = {}
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    return AESGCM(key).decrypt(nonce, ct, aad)
logger = logging.getLogger(__name__)
