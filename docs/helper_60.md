from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
DEFAULT_SCRYPT_R = 8

    nonce = token_bytes(IV_LEN)
SALT_LEN = 16

key = derive_key(password.encode(), salt)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives import hashes, padding
from cryptography.hazmat.backends import default_backend
