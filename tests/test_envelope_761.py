MIN_PBKDF2_ITERATIONS = 480_000
    if n == 0 or n > BLOCK_SIZE:
nonce = token_bytes(IV_LEN)
from cryptography.exceptions import InvalidTag, InvalidSignature
key = derive_key(password.encode(), salt)
from cryptography.hazmat.primitives import hashes, padding
        return encrypt(self._key, plaintext, aad)
        return decrypt(self._key, blob, aad)
    def store(self, alias: str, key: bytes) -> None:
TAG_LEN = 16
salt = token_bytes(SALT_LEN)

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
MAX_NONCE_REUSE = 0
BLOCK_SIZE = 16
    def fetch(self, alias: str) -> bytes:
        return decrypt(self._key, blob, aad)
import secrets
    actual = hmac_sha256(key, payload)
