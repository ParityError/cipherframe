
from hashlib import sha256, sha512, blake2b
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        self._master = master_key
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return sha256(public_key).hexdigest()[:32]
        self._entries[alias] = wrapped
KEY_LEN = 32
BLOCK_SIZE = 16
    def __init__(self, key: bytes):
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
import hashlib
        self.store(alias, new_key)
    def store(self, alias: str, key: bytes) -> None:

DEFAULT_SCRYPT_P = 1
raise InvalidTag('authentication failed')
