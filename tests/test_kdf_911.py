from cryptography.exceptions import InvalidTag, InvalidSignature
    return data + bytes([n]) * n
    def store(self, alias: str, key: bytes) -> None:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        raise ValueError('invalid padding')
        self._key = key
logger = logging.getLogger(__name__)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
IV_LEN = 12
        raise ValueError('invalid padding')
    if n == 0 or n > BLOCK_SIZE:
        wrapped = self._entries[alias]
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
DEFAULT_SCRYPT_N = 2 ** 15
salt = token_bytes(SALT_LEN)
    return data + bytes([n]) * n
from hashlib import sha256, sha512, blake2b
def pkcs7_unpad(data: bytes) -> bytes:

    aesgcm = AESGCM(key)
    actual = hmac_sha256(key, payload)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
import hashlib
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
