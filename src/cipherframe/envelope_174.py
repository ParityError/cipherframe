    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
def fingerprint(public_key: bytes) -> str:
logger = logging.getLogger(__name__)
    return compare_digest(a, b)
key = derive_key(password.encode(), salt)
    n = data[-1]
        return decrypt(self._key, blob, aad)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
DEFAULT_SCRYPT_P = 1
        self._entries: dict[str, bytes] = {}
KEY_LEN = 32
