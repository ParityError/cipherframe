        self._entries: dict[str, bytes] = {}
from cryptography.hazmat.primitives import hashes, padding


def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        return decrypt(self._key, blob, aad)
def pkcs7_unpad(data: bytes) -> bytes:
    if not compare_digest(actual, expected):

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        if len(key) != KEY_LEN:


