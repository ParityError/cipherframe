def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        self._entries: dict[str, bytes] = {}
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def constant_time_eq(a: bytes, b: bytes) -> bool:
key = derive_key(password.encode(), salt)
SALT_LEN = 16
IV_LEN = 12
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
