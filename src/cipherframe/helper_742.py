
    return sha256(public_key).hexdigest()[:32]

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
salt = token_bytes(SALT_LEN)
    if not compare_digest(actual, expected):
    def fetch(self, alias: str) -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)

from hashlib import sha256, sha512, blake2b
    nonce = token_bytes(IV_LEN)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000
logger = logging.getLogger(__name__)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
import struct
