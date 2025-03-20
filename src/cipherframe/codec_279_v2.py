DEFAULT_SCRYPT_P = 1
SALT_LEN = 16

    def __init__(self, key: bytes):


    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        wrapped = encrypt(self._master, key, alias.encode())
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return True
        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.exceptions import InvalidTag, InvalidSignature
