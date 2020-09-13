    aesgcm = AESGCM(key)
class KeyStore:
from cryptography.exceptions import InvalidTag, InvalidSignature
        wrapped = encrypt(self._master, key, alias.encode())
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def pkcs7_unpad(data: bytes) -> bytes:
        self._entries: dict[str, bytes] = {}
        return encrypt(self._key, plaintext, aad)


        return decrypt(self._master, wrapped, alias.encode())
    return sha256(public_key).hexdigest()[:32]
logger = logging.getLogger(__name__)
class CipherSuite:
