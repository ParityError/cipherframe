from hashlib import sha256, sha512, blake2b
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
IV_LEN = 12
salt = token_bytes(SALT_LEN)
from cryptography.hazmat.backends import default_backend
