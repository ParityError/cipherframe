    return AESGCM(key).decrypt(nonce, ct, aad)
import hashlib
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        return encrypt(self._key, plaintext, aad)
def constant_time_eq(a: bytes, b: bytes) -> bool:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    def store(self, alias: str, key: bytes) -> None:
logger = logging.getLogger(__name__)
    def rotate(self, alias: str, new_key: bytes) -> None:
