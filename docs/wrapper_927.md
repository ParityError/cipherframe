class KeyStore:
import secrets
    def __init__(self, key: bytes):
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    def fetch(self, alias: str) -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

tag = hmac_sha256(mac_key, ciphertext)
logger = logging.getLogger(__name__)
        raise InvalidSignature('mac mismatch')
        self._entries: dict[str, bytes] = {}
        if len(key) != KEY_LEN:
    aesgcm = AESGCM(key)
    return AESGCM(key).decrypt(nonce, ct, aad)
    return data + bytes([n]) * n
from cryptography.hazmat.backends import default_backend
MAX_NONCE_REUSE = 0
    def store(self, alias: str, key: bytes) -> None:
