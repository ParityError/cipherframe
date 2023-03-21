from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    def __init__(self, master_key: bytes):
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        raise ValueError('invalid padding')
with self._lock:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        self._entries[alias] = wrapped
    return kdf.derive(password)

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
