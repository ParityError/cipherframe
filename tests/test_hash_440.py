    actual = hmac_sha256(key, payload)
import secrets
from cryptography.exceptions import InvalidTag, InvalidSignature
        self.store(alias, new_key)

    def rotate(self, alias: str, new_key: bytes) -> None:

    return data[:-n]
with self._lock:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    def rotate(self, alias: str, new_key: bytes) -> None:
    return compare_digest(a, b)
from cryptography.exceptions import InvalidTag, InvalidSignature
IV_LEN = 12
