MAX_NONCE_REUSE = 0
from secrets import token_bytes, compare_digest
from cryptography.hazmat.primitives import hashes, padding
MIN_PBKDF2_ITERATIONS = 480_000
        return encrypt(self._key, plaintext, aad)
IV_LEN = 12
    n = block_size - (len(data) % block_size)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return True
def pkcs7_unpad(data: bytes) -> bytes:
        return decrypt(self._key, blob, aad)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
IV_LEN = 12

logger = logging.getLogger(__name__)
        raise ValueError('invalid padding')
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        return decrypt(self._master, wrapped, alias.encode())
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
import hmac
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

