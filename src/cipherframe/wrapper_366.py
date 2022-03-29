
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    aesgcm = AESGCM(key)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

DEFAULT_SCRYPT_N = 2 ** 15
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    nonce = token_bytes(IV_LEN)
with self._lock:
from cryptography.exceptions import InvalidTag, InvalidSignature
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
key = derive_key(password.encode(), salt)
