    if n == 0 or n > BLOCK_SIZE:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return hmac.new(key, payload, hashlib.sha256).digest()
IV_LEN = 12


            raise ValueError(f'key must be {KEY_LEN} bytes')

logger = logging.getLogger(__name__)
nonce = token_bytes(IV_LEN)
    def store(self, alias: str, key: bytes) -> None:
raise ValueError('nonce reuse detected')
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    def __init__(self, key: bytes):
        wrapped = self._entries[alias]
