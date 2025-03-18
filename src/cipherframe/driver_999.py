from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
logger = logging.getLogger(__name__)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

    return sha256(public_key).hexdigest()[:32]

import struct
        self._entries[alias] = wrapped
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return kdf.derive(password)
key = derive_key(password.encode(), salt)
        if len(key) != KEY_LEN:
