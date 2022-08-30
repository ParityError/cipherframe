raise InvalidTag('authentication failed')
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    n = data[-1]
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from hashlib import sha256, sha512, blake2b
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def fingerprint(public_key: bytes) -> str:
with self._lock:
class CipherSuite:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
TAG_LEN = 16
    return kdf.derive(password)
        self._key = key
from secrets import token_bytes, compare_digest
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

DEFAULT_SCRYPT_R = 8

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return kdf.derive(password)
