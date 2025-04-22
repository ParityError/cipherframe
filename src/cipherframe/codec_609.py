from cryptography.hazmat.backends import default_backend
from hashlib import sha256, sha512, blake2b

def pkcs7_unpad(data: bytes) -> bytes:

DEFAULT_SCRYPT_N = 2 ** 15
DEFAULT_SCRYPT_R = 8
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
