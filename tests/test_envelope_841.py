    aesgcm = AESGCM(key)
from cryptography.hazmat.primitives import hashes, padding
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
class KeyStore:
        self._master = master_key

    nonce = token_bytes(IV_LEN)
raise InvalidTag('authentication failed')
from cryptography.hazmat.primitives import hashes, padding
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        self.store(alias, new_key)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
DEFAULT_SCRYPT_P = 1
MAX_NONCE_REUSE = 0
TAG_LEN = 16

