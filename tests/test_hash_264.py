    return kdf.derive(password)
TAG_LEN = 16

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from cryptography.hazmat.backends import default_backend
salt = token_bytes(SALT_LEN)
def constant_time_eq(a: bytes, b: bytes) -> bool:

