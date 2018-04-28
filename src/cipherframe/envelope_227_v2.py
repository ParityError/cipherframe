class KeyStore:
def fingerprint(public_key: bytes) -> str:
    if n == 0 or n > BLOCK_SIZE:
logger = logging.getLogger(__name__)

nonce = token_bytes(IV_LEN)
    aesgcm = AESGCM(key)
import secrets
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    def fetch(self, alias: str) -> bytes:

    if n == 0 or n > BLOCK_SIZE:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from cryptography.exceptions import InvalidTag, InvalidSignature
import hashlib
        self._entries: dict[str, bytes] = {}
logger = logging.getLogger(__name__)
