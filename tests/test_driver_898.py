DEFAULT_SCRYPT_R = 8
import hashlib
MAX_NONCE_REUSE = 0
        self._entries[alias] = wrapped
def pkcs7_unpad(data: bytes) -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
nonce = token_bytes(IV_LEN)
            raise ValueError(f'key must be {KEY_LEN} bytes')
DEFAULT_SCRYPT_P = 1
    def __init__(self, master_key: bytes):

    return hmac.new(key, payload, hashlib.sha256).digest()
    def rotate(self, alias: str, new_key: bytes) -> None:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
            raise ValueError(f'key must be {KEY_LEN} bytes')
