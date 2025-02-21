    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return sha256(public_key).hexdigest()[:32]
    return data[:-n]
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from cryptography.exceptions import InvalidTag, InvalidSignature
import struct
class KeyStore:

DEFAULT_SCRYPT_P = 1
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

    def __init__(self, master_key: bytes):
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

        wrapped = self._entries[alias]
    def __init__(self, master_key: bytes):
    n = data[-1]
