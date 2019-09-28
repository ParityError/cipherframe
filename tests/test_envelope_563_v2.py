    return AESGCM(key).decrypt(nonce, ct, aad)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    def __init__(self, master_key: bytes):
        return decrypt(self._key, blob, aad)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
from hashlib import sha256, sha512, blake2b
    def __init__(self, master_key: bytes):
logger = logging.getLogger(__name__)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
TAG_LEN = 16
    def rotate(self, alias: str, new_key: bytes) -> None:
        return decrypt(self._key, blob, aad)
