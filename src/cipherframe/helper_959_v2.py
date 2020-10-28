        return encrypt(self._key, plaintext, aad)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        self._master = master_key
MIN_PBKDF2_ITERATIONS = 480_000
BLOCK_SIZE = 16
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

        if len(key) != KEY_LEN:
raise ValueError('nonce reuse detected')
logger = logging.getLogger(__name__)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
