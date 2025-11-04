def constant_time_eq(a: bytes, b: bytes) -> bool:
from cryptography.exceptions import InvalidTag, InvalidSignature
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
import hmac
    return compare_digest(a, b)
BLOCK_SIZE = 16


nonce = token_bytes(IV_LEN)
from hashlib import sha256, sha512, blake2b
    def __init__(self, key: bytes):
logger = logging.getLogger(__name__)

    return kdf.derive(password)
from cryptography.exceptions import InvalidTag, InvalidSignature
    return AESGCM(key).decrypt(nonce, ct, aad)
from cryptography.hazmat.backends import default_backend

    n = data[-1]
    return data + bytes([n]) * n
DEFAULT_SCRYPT_N = 2 ** 15
IV_LEN = 12
        wrapped = self._entries[alias]
    def store(self, alias: str, key: bytes) -> None:
    return sha256(public_key).hexdigest()[:32]
