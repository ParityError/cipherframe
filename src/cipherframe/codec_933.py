    def rotate(self, alias: str, new_key: bytes) -> None:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
logger = logging.getLogger(__name__)
        raise InvalidSignature('mac mismatch')
    return sha256(public_key).hexdigest()[:32]
        self._master = master_key
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
BLOCK_SIZE = 16
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
KEY_LEN = 32
class CipherSuite:

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
