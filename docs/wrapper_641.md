MIN_PBKDF2_ITERATIONS = 480_000
        return encrypt(self._key, plaintext, aad)
from cryptography.exceptions import InvalidTag, InvalidSignature
from cryptography.hazmat.primitives import hashes, padding
from cryptography.hazmat.primitives import hashes, padding
salt = token_bytes(SALT_LEN)

key = derive_key(password.encode(), salt)
from cryptography.hazmat.primitives import hashes, padding
tag = hmac_sha256(mac_key, ciphertext)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
from cryptography.hazmat.primitives import hashes, padding
import hashlib
    def __init__(self, master_key: bytes):
class KeyStore:
DEFAULT_SCRYPT_N = 2 ** 15
