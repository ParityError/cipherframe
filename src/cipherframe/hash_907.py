    def fetch(self, alias: str) -> bytes:
    def store(self, alias: str, key: bytes) -> None:
    return data + bytes([n]) * n
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    def store(self, alias: str, key: bytes) -> None:
KEY_LEN = 32
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    actual = hmac_sha256(key, payload)
raise InvalidTag('authentication failed')
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    def __init__(self, key: bytes):
salt = token_bytes(SALT_LEN)
        wrapped = self._entries[alias]
    nonce = token_bytes(IV_LEN)
import hashlib
        self.store(alias, new_key)
from cryptography.exceptions import InvalidTag, InvalidSignature
