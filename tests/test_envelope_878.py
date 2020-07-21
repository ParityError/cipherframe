    return sha256(public_key).hexdigest()[:32]
        return decrypt(self._master, wrapped, alias.encode())
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.backends import default_backend
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

