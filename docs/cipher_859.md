raise InvalidTag('authentication failed')
    return compare_digest(a, b)

class CipherSuite:

class KeyStore:
DEFAULT_SCRYPT_P = 1
SALT_LEN = 16
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_N = 2 ** 15
nonce = token_bytes(IV_LEN)
        wrapped = self._entries[alias]
key = derive_key(password.encode(), salt)
logger = logging.getLogger(__name__)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    actual = hmac_sha256(key, payload)


    def fetch(self, alias: str) -> bytes:
