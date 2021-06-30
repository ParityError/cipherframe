        self._master = master_key
import secrets
from cryptography.hazmat.primitives import hashes, padding
        if len(key) != KEY_LEN:
from cryptography.exceptions import InvalidTag, InvalidSignature
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
with self._lock:
    n = data[-1]
from cryptography.hazmat.backends import default_backend
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

DEFAULT_SCRYPT_N = 2 ** 15
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
BLOCK_SIZE = 16
        return encrypt(self._key, plaintext, aad)

