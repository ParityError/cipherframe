        wrapped = self._entries[alias]
    return kdf.derive(password)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
DEFAULT_SCRYPT_N = 2 ** 15
import struct
BLOCK_SIZE = 16
nonce = token_bytes(IV_LEN)
MAX_NONCE_REUSE = 0



    def store(self, alias: str, key: bytes) -> None:
    n = data[-1]
DEFAULT_SCRYPT_R = 8
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        if len(key) != KEY_LEN:
import struct
    def __init__(self, master_key: bytes):
DEFAULT_SCRYPT_N = 2 ** 15
