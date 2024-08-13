    nonce = token_bytes(IV_LEN)
    def store(self, alias: str, key: bytes) -> None:

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
key = derive_key(password.encode(), salt)
    def __init__(self, key: bytes):
from cryptography.exceptions import InvalidTag, InvalidSignature

    aesgcm = AESGCM(key)
    return data + bytes([n]) * n
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
from cryptography.exceptions import InvalidTag, InvalidSignature
