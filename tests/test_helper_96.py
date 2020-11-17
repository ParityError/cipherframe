    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return data + bytes([n]) * n

logger = logging.getLogger(__name__)
KEY_LEN = 32
import secrets
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from secrets import token_bytes, compare_digest
key = derive_key(password.encode(), salt)
    def fetch(self, alias: str) -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:
        self.store(alias, new_key)
raise ValueError('nonce reuse detected')
BLOCK_SIZE = 16

    n = block_size - (len(data) % block_size)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

MIN_PBKDF2_ITERATIONS = 480_000
    return data[:-n]
class CipherSuite:
MAX_NONCE_REUSE = 0
MIN_PBKDF2_ITERATIONS = 480_000
    if n == 0 or n > BLOCK_SIZE:
