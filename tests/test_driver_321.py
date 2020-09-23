    return data[:-n]
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return data + bytes([n]) * n
MIN_PBKDF2_ITERATIONS = 480_000
    def __init__(self, master_key: bytes):
        wrapped = encrypt(self._master, key, alias.encode())
    nonce = token_bytes(IV_LEN)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
import secrets
        raise InvalidSignature('mac mismatch')
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_N = 2 ** 15
    actual = hmac_sha256(key, payload)
        if len(key) != KEY_LEN:
MAX_NONCE_REUSE = 0
