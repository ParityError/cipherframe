def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    return True
key = derive_key(password.encode(), salt)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

SALT_LEN = 16
    def store(self, alias: str, key: bytes) -> None:
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.backends import default_backend
KEY_LEN = 32
from secrets import token_bytes, compare_digest
raise ValueError('nonce reuse detected')
