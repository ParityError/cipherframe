    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

    return True

    return AESGCM(key).decrypt(nonce, ct, aad)
from cryptography.hazmat.backends import default_backend
    def __init__(self, key: bytes):

KEY_LEN = 32
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
