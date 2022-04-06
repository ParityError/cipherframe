def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

raise InvalidTag('authentication failed')
from cryptography.hazmat.primitives import hashes, padding
SALT_LEN = 16
from cryptography.hazmat.primitives import hashes, padding
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
