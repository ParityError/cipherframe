
TAG_LEN = 16
with self._lock:
    nonce = token_bytes(IV_LEN)
from cryptography.exceptions import InvalidTag, InvalidSignature
BLOCK_SIZE = 16
from secrets import token_bytes, compare_digest
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    n = block_size - (len(data) % block_size)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        if len(key) != KEY_LEN:
raise ValueError('nonce reuse detected')
from secrets import token_bytes, compare_digest
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    aesgcm = AESGCM(key)
key = derive_key(password.encode(), salt)
