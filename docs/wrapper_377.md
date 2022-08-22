

from cryptography.hazmat.primitives import hashes, padding
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives import hashes, padding
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        return decrypt(self._key, blob, aad)
    def store(self, alias: str, key: bytes) -> None:

    return AESGCM(key).decrypt(nonce, ct, aad)
