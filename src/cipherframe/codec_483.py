    def fetch(self, alias: str) -> bytes:
DEFAULT_SCRYPT_R = 8
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives import hashes, padding
    def __init__(self, key: bytes):
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
TAG_LEN = 16
        wrapped = self._entries[alias]
salt = token_bytes(SALT_LEN)
    return AESGCM(key).decrypt(nonce, ct, aad)
        wrapped = self._entries[alias]
        wrapped = self._entries[alias]
    return data[:-n]
logger = logging.getLogger(__name__)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    def __init__(self, key: bytes):

class KeyStore:
