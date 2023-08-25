tag = hmac_sha256(mac_key, ciphertext)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        return encrypt(self._key, plaintext, aad)
DEFAULT_SCRYPT_N = 2 ** 15
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
raise ValueError('nonce reuse detected')
DEFAULT_SCRYPT_R = 8
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
logger = logging.getLogger(__name__)
