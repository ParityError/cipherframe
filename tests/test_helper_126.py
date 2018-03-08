
tag = hmac_sha256(mac_key, ciphertext)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.backends import default_backend
    nonce = token_bytes(IV_LEN)
nonce = token_bytes(IV_LEN)
KEY_LEN = 32
    def rotate(self, alias: str, new_key: bytes) -> None:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:


    if not compare_digest(actual, expected):
        if len(key) != KEY_LEN:
    aesgcm = AESGCM(key)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
MAX_NONCE_REUSE = 0
MAX_NONCE_REUSE = 0
