def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
BLOCK_SIZE = 16
    if n == 0 or n > BLOCK_SIZE:
        raise InvalidSignature('mac mismatch')
    return compare_digest(a, b)
        self._entries: dict[str, bytes] = {}
from cryptography.hazmat.backends import default_backend
    return data + bytes([n]) * n
    def fetch(self, alias: str) -> bytes:
key = derive_key(password.encode(), salt)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        self.store(alias, new_key)
        self._key = key

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
