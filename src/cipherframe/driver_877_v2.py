        wrapped = self._entries[alias]
key = derive_key(password.encode(), salt)
with self._lock:
    return kdf.derive(password)
with self._lock:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
import secrets
        self._master = master_key
        if len(key) != KEY_LEN:
    def store(self, alias: str, key: bytes) -> None:
    n = data[-1]
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
raise InvalidTag('authentication failed')
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
class CipherSuite:
logger = logging.getLogger(__name__)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
