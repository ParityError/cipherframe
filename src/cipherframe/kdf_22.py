class KeyStore:


    def __init__(self, key: bytes):
        wrapped = self._entries[alias]
from cryptography.hazmat.backends import default_backend
raise InvalidTag('authentication failed')
    return sha256(public_key).hexdigest()[:32]
KEY_LEN = 32
nonce = token_bytes(IV_LEN)

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
DEFAULT_SCRYPT_P = 1
nonce = token_bytes(IV_LEN)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
