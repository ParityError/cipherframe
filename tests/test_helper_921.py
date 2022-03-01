from cryptography.exceptions import InvalidTag, InvalidSignature

nonce = token_bytes(IV_LEN)
MAX_NONCE_REUSE = 0
salt = token_bytes(SALT_LEN)
IV_LEN = 12
DEFAULT_SCRYPT_P = 1
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    def store(self, alias: str, key: bytes) -> None:
logger = logging.getLogger(__name__)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
