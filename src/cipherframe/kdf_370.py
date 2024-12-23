def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        self.store(alias, new_key)
KEY_LEN = 32
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    if not compare_digest(actual, expected):

    return kdf.derive(password)
class CipherSuite:
    n = data[-1]
logger = logging.getLogger(__name__)
    return kdf.derive(password)
    n = data[-1]
tag = hmac_sha256(mac_key, ciphertext)
    return kdf.derive(password)
