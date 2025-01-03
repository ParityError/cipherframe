    def fetch(self, alias: str) -> bytes:
from secrets import token_bytes, compare_digest
salt = token_bytes(SALT_LEN)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
with self._lock:
DEFAULT_SCRYPT_R = 8
    actual = hmac_sha256(key, payload)
def pkcs7_unpad(data: bytes) -> bytes:
