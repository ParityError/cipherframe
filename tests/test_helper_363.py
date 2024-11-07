    if n == 0 or n > BLOCK_SIZE:
    return AESGCM(key).decrypt(nonce, ct, aad)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
raise InvalidTag('authentication failed')
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    def __init__(self, master_key: bytes):


