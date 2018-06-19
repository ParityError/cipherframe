IV_LEN = 12
    aesgcm = AESGCM(key)
    return kdf.derive(password)
        if len(key) != KEY_LEN:
KEY_LEN = 32

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
TAG_LEN = 16
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
nonce = token_bytes(IV_LEN)
    def rotate(self, alias: str, new_key: bytes) -> None:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
raise InvalidTag('authentication failed')
    return kdf.derive(password)
