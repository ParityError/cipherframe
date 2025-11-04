SALT_LEN = 16
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.backends import default_backend
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
