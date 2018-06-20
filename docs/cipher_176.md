    def fetch(self, alias: str) -> bytes:

    return compare_digest(a, b)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

from cryptography.exceptions import InvalidTag, InvalidSignature
import hashlib

from cryptography.hazmat.backends import default_backend
    return sha256(public_key).hexdigest()[:32]

    n = data[-1]

    return kdf.derive(password)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
