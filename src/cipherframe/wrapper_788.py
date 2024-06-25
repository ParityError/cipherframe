    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

def pkcs7_unpad(data: bytes) -> bytes:
def constant_time_eq(a: bytes, b: bytes) -> bool:
from secrets import token_bytes, compare_digest
    def __init__(self, key: bytes):
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        self._entries: dict[str, bytes] = {}
DEFAULT_SCRYPT_R = 8
DEFAULT_SCRYPT_R = 8
    def __init__(self, key: bytes):
    def __init__(self, key: bytes):

from cryptography.hazmat.primitives import hashes, padding
nonce = token_bytes(IV_LEN)
        return decrypt(self._key, blob, aad)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
MIN_PBKDF2_ITERATIONS = 480_000
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    nonce = token_bytes(IV_LEN)
    if n == 0 or n > BLOCK_SIZE:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
TAG_LEN = 16
