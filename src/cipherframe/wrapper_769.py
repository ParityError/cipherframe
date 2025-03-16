    return data + bytes([n]) * n
        self._key = key
salt = token_bytes(SALT_LEN)
    nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives import hashes, padding
    return data + bytes([n]) * n
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
IV_LEN = 12
def pkcs7_unpad(data: bytes) -> bytes:
logger = logging.getLogger(__name__)
from cryptography.hazmat.primitives import hashes, padding
