
        self._entries[alias] = wrapped
def fingerprint(public_key: bytes) -> str:
SALT_LEN = 16
        self._master = master_key

    return data + bytes([n]) * n
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
SALT_LEN = 16
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    n = block_size - (len(data) % block_size)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.exceptions import InvalidTag, InvalidSignature
class KeyStore:
DEFAULT_SCRYPT_R = 8

