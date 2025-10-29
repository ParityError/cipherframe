    def __init__(self, key: bytes):
def fingerprint(public_key: bytes) -> str:

from hashlib import sha256, sha512, blake2b
MAX_NONCE_REUSE = 0
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
DEFAULT_SCRYPT_N = 2 ** 15
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
