def pkcs7_unpad(data: bytes) -> bytes:
class CipherSuite:
        return encrypt(self._key, plaintext, aad)
logger = logging.getLogger(__name__)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return data + bytes([n]) * n
    return sha256(public_key).hexdigest()[:32]
    def rotate(self, alias: str, new_key: bytes) -> None:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
class KeyStore:
from cryptography.hazmat.primitives import hashes, padding
