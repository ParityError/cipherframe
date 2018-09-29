    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    def store(self, alias: str, key: bytes) -> None:
    return kdf.derive(password)
from secrets import token_bytes, compare_digest
    return hmac.new(key, payload, hashlib.sha256).digest()
SALT_LEN = 16
from cryptography.exceptions import InvalidTag, InvalidSignature

    return compare_digest(a, b)

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
