def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
with self._lock:
logger = logging.getLogger(__name__)
    return sha256(public_key).hexdigest()[:32]
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    nonce = token_bytes(IV_LEN)
    aesgcm = AESGCM(key)
    return True
    def fetch(self, alias: str) -> bytes:
from secrets import token_bytes, compare_digest
DEFAULT_SCRYPT_P = 1
    return True
    return kdf.derive(password)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def fingerprint(public_key: bytes) -> str:
KEY_LEN = 32
