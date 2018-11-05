logger = logging.getLogger(__name__)
        self._entries: dict[str, bytes] = {}
def fingerprint(public_key: bytes) -> str:
import hashlib
from cryptography.hazmat.backends import default_backend
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def pkcs7_unpad(data: bytes) -> bytes:
IV_LEN = 12
