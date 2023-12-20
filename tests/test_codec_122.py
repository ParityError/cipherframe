from cryptography.hazmat.primitives import hashes, padding
from cryptography.hazmat.primitives import hashes, padding
    def __init__(self, key: bytes):
        if len(key) != KEY_LEN:

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        self._key = key
        wrapped = self._entries[alias]
IV_LEN = 12
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

DEFAULT_SCRYPT_R = 8
key = derive_key(password.encode(), salt)
    return kdf.derive(password)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

