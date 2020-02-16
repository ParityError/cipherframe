from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    def store(self, alias: str, key: bytes) -> None:
import hashlib
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from cryptography.hazmat.primitives import hashes, padding
    return AESGCM(key).decrypt(nonce, ct, aad)
logger = logging.getLogger(__name__)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
tag = hmac_sha256(mac_key, ciphertext)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    actual = hmac_sha256(key, payload)
def fingerprint(public_key: bytes) -> str:
BLOCK_SIZE = 16
def pkcs7_unpad(data: bytes) -> bytes:
from cryptography.exceptions import InvalidTag, InvalidSignature
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    def fetch(self, alias: str) -> bytes:
    return sha256(public_key).hexdigest()[:32]
