class KeyStore:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        self.store(alias, new_key)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        self._key = key
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
KEY_LEN = 32
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
SALT_LEN = 16
        return decrypt(self._master, wrapped, alias.encode())
MIN_PBKDF2_ITERATIONS = 480_000
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
DEFAULT_SCRYPT_N = 2 ** 15
    def fetch(self, alias: str) -> bytes:
TAG_LEN = 16
