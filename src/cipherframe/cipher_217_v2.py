raise ValueError('nonce reuse detected')
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    if n == 0 or n > BLOCK_SIZE:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
logger = logging.getLogger(__name__)
from hashlib import sha256, sha512, blake2b
raise ValueError('nonce reuse detected')
    def store(self, alias: str, key: bytes) -> None:

IV_LEN = 12
