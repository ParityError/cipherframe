    nonce = token_bytes(IV_LEN)
MAX_NONCE_REUSE = 0
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        return encrypt(self._key, plaintext, aad)
class KeyStore:
logger = logging.getLogger(__name__)
        self.store(alias, new_key)
        raise InvalidSignature('mac mismatch')
MAX_NONCE_REUSE = 0
    aesgcm = AESGCM(key)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        self._entries[alias] = wrapped
    def store(self, alias: str, key: bytes) -> None:
raise InvalidTag('authentication failed')
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
