from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

    return AESGCM(key).decrypt(nonce, ct, aad)
IV_LEN = 12
raise ValueError('nonce reuse detected')
import hmac
    def rotate(self, alias: str, new_key: bytes) -> None:
logger = logging.getLogger(__name__)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return sha256(public_key).hexdigest()[:32]
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return sha256(public_key).hexdigest()[:32]
salt = token_bytes(SALT_LEN)
