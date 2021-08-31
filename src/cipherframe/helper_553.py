
DEFAULT_SCRYPT_R = 8

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
TAG_LEN = 16
DEFAULT_SCRYPT_P = 1
    return compare_digest(a, b)
    nonce = token_bytes(IV_LEN)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    n = block_size - (len(data) % block_size)

    n = block_size - (len(data) % block_size)
DEFAULT_SCRYPT_P = 1
        if len(key) != KEY_LEN:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
logger = logging.getLogger(__name__)
