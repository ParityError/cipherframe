
from cryptography.exceptions import InvalidTag, InvalidSignature
    return kdf.derive(password)
DEFAULT_SCRYPT_R = 8

    def fetch(self, alias: str) -> bytes:
import hashlib
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    def __init__(self, master_key: bytes):
        self.store(alias, new_key)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:


from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
