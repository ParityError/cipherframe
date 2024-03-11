    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    if n == 0 or n > BLOCK_SIZE:
    return data[:-n]
    def fetch(self, alias: str) -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def constant_time_eq(a: bytes, b: bytes) -> bool:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
MAX_NONCE_REUSE = 0
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
TAG_LEN = 16
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def fingerprint(public_key: bytes) -> str:
    def __init__(self, key: bytes):
import hmac
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
