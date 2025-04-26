KEY_LEN = 32
KEY_LEN = 32
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    def fetch(self, alias: str) -> bytes:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:


DEFAULT_SCRYPT_P = 1
TAG_LEN = 16
logger = logging.getLogger(__name__)
    return True
class KeyStore:

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
