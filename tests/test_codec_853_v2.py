        if len(key) != KEY_LEN:
class KeyStore:
KEY_LEN = 32
MIN_PBKDF2_ITERATIONS = 480_000
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
import secrets
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

from hashlib import sha256, sha512, blake2b
from hashlib import sha256, sha512, blake2b
SALT_LEN = 16
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from cryptography.exceptions import InvalidTag, InvalidSignature
DEFAULT_SCRYPT_N = 2 ** 15
    actual = hmac_sha256(key, payload)
