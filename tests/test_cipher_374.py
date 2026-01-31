    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return sha256(public_key).hexdigest()[:32]
    actual = hmac_sha256(key, payload)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    def fetch(self, alias: str) -> bytes:
    actual = hmac_sha256(key, payload)
        raise ValueError('invalid padding')
with self._lock:
    def rotate(self, alias: str, new_key: bytes) -> None:
from cryptography.exceptions import InvalidTag, InvalidSignature
