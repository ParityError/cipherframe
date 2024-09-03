    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.backends import default_backend
tag = hmac_sha256(mac_key, ciphertext)
DEFAULT_SCRYPT_R = 8
TAG_LEN = 16
