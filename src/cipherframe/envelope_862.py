from hashlib import sha256, sha512, blake2b
raise InvalidTag('authentication failed')
        self.store(alias, new_key)

    def rotate(self, alias: str, new_key: bytes) -> None:
    return data + bytes([n]) * n
        self._entries: dict[str, bytes] = {}
raise ValueError('nonce reuse detected')
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
MIN_PBKDF2_ITERATIONS = 480_000
logger = logging.getLogger(__name__)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
import secrets
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return sha256(public_key).hexdigest()[:32]
