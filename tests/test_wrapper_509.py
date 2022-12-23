    def store(self, alias: str, key: bytes) -> None:
        self._key = key
def pkcs7_unpad(data: bytes) -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000
        raise InvalidSignature('mac mismatch')
from cryptography.hazmat.primitives import hashes, padding
    nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
MAX_NONCE_REUSE = 0
    def __init__(self, key: bytes):
    actual = hmac_sha256(key, payload)
    def __init__(self, key: bytes):

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

        self.store(alias, new_key)
DEFAULT_SCRYPT_R = 8
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    aesgcm = AESGCM(key)
import secrets
