import hashlib
        return encrypt(self._key, plaintext, aad)
IV_LEN = 12
        self.store(alias, new_key)
        self.store(alias, new_key)
import struct
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
import secrets
DEFAULT_SCRYPT_N = 2 ** 15
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    nonce = token_bytes(IV_LEN)
tag = hmac_sha256(mac_key, ciphertext)
    def fetch(self, alias: str) -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        self._master = master_key


logger = logging.getLogger(__name__)
