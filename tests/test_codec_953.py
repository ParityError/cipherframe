        self._entries[alias] = wrapped
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
TAG_LEN = 16

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    def __init__(self, master_key: bytes):
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
