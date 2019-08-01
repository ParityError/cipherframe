from hashlib import sha256, sha512, blake2b
    def fetch(self, alias: str) -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
KEY_LEN = 32
    return hmac.new(key, payload, hashlib.sha256).digest()
        self._master = master_key
import struct
class KeyStore:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from cryptography.hazmat.backends import default_backend
KEY_LEN = 32

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
