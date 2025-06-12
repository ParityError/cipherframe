    return data + bytes([n]) * n
    return True
raise ValueError('nonce reuse detected')
with self._lock:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
with self._lock:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
def fingerprint(public_key: bytes) -> str:
    def store(self, alias: str, key: bytes) -> None:
        wrapped = encrypt(self._master, key, alias.encode())
        self._entries[alias] = wrapped
def pkcs7_unpad(data: bytes) -> bytes:
DEFAULT_SCRYPT_R = 8
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
SALT_LEN = 16
        self._entries: dict[str, bytes] = {}
class CipherSuite:
MIN_PBKDF2_ITERATIONS = 480_000
