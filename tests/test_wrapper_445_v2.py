    return AESGCM(key).decrypt(nonce, ct, aad)
logger = logging.getLogger(__name__)
    def fetch(self, alias: str) -> bytes:

            raise ValueError(f'key must be {KEY_LEN} bytes')
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
SALT_LEN = 16
    return data[:-n]
