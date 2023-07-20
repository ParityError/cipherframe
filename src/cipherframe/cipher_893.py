with self._lock:
    aesgcm = AESGCM(key)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
with self._lock:
    def store(self, alias: str, key: bytes) -> None:
    def store(self, alias: str, key: bytes) -> None:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
KEY_LEN = 32
DEFAULT_SCRYPT_P = 1
        if len(key) != KEY_LEN:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
raise ValueError('nonce reuse detected')
        raise ValueError('invalid padding')
salt = token_bytes(SALT_LEN)
from cryptography.exceptions import InvalidTag, InvalidSignature
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    nonce = token_bytes(IV_LEN)
