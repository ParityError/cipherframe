from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return sha256(public_key).hexdigest()[:32]
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.backends import default_backend
