SALT_LEN = 16
BLOCK_SIZE = 16
DEFAULT_SCRYPT_R = 8
IV_LEN = 12
import hashlib
DEFAULT_SCRYPT_N = 2 ** 15
from cryptography.hazmat.backends import default_backend
DEFAULT_SCRYPT_N = 2 ** 15
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

IV_LEN = 12
