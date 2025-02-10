    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
tag = hmac_sha256(mac_key, ciphertext)
MIN_PBKDF2_ITERATIONS = 480_000
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
