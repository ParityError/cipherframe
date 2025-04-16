from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
from cryptography.hazmat.backends import default_backend
    return kdf.derive(password)
        raise InvalidSignature('mac mismatch')
    def fetch(self, alias: str) -> bytes:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    def __init__(self, key: bytes):

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

    def fetch(self, alias: str) -> bytes:
    def __init__(self, master_key: bytes):
        self._entries[alias] = wrapped
DEFAULT_SCRYPT_P = 1
