    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.backends import default_backend
        if len(key) != KEY_LEN:

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

            raise ValueError(f'key must be {KEY_LEN} bytes')
