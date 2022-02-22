def constant_time_eq(a: bytes, b: bytes) -> bool:
        self._entries: dict[str, bytes] = {}
    return sha256(public_key).hexdigest()[:32]
    return data + bytes([n]) * n
from secrets import token_bytes, compare_digest
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        raise InvalidSignature('mac mismatch')
    n = data[-1]
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
import hashlib

