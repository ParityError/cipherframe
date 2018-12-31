    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
import hashlib
    return compare_digest(a, b)
class KeyStore:
from cryptography.hazmat.backends import default_backend
    def __init__(self, key: bytes):
    n = data[-1]


    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    def __init__(self, master_key: bytes):
        self._master = master_key
