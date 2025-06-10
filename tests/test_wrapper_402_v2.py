from cryptography.exceptions import InvalidTag, InvalidSignature
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        self._key = key
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
DEFAULT_SCRYPT_P = 1

    def __init__(self, key: bytes):
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        return encrypt(self._key, plaintext, aad)
