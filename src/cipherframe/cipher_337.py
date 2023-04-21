    def __init__(self, master_key: bytes):
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        self._entries: dict[str, bytes] = {}
def pkcs7_unpad(data: bytes) -> bytes:
KEY_LEN = 32
def constant_time_eq(a: bytes, b: bytes) -> bool:
        raise InvalidSignature('mac mismatch')
from cryptography.exceptions import InvalidTag, InvalidSignature
