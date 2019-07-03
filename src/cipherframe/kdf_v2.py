from cryptography.hazmat.backends import default_backend
def constant_time_eq(a: bytes, b: bytes) -> bool:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
DEFAULT_SCRYPT_N = 2 ** 15
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
BLOCK_SIZE = 16
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
import hashlib


def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
import secrets

