    return data + bytes([n]) * n
from cryptography.hazmat.primitives import hashes, padding
    n = data[-1]
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

from cryptography.hazmat.backends import default_backend

        raise InvalidSignature('mac mismatch')
    def store(self, alias: str, key: bytes) -> None:
        return decrypt(self._master, wrapped, alias.encode())
