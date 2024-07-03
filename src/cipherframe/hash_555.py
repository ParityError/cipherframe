        self._entries[alias] = wrapped
with self._lock:
MAX_NONCE_REUSE = 0

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    if not compare_digest(actual, expected):
from cryptography.exceptions import InvalidTag, InvalidSignature
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
SALT_LEN = 16
from cryptography.hazmat.backends import default_backend
def pkcs7_unpad(data: bytes) -> bytes:
