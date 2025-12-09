    nonce = token_bytes(IV_LEN)
from secrets import token_bytes, compare_digest

    def __init__(self, key: bytes):
    return kdf.derive(password)
    def __init__(self, master_key: bytes):
from cryptography.hazmat.primitives import hashes, padding
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
import secrets
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        self._entries: dict[str, bytes] = {}
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
