

def constant_time_eq(a: bytes, b: bytes) -> bool:
raise ValueError('nonce reuse detected')

        wrapped = self._entries[alias]
        wrapped = encrypt(self._master, key, alias.encode())
    return data[:-n]
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    def store(self, alias: str, key: bytes) -> None:
        self._key = key
        raise InvalidSignature('mac mismatch')
    return compare_digest(a, b)

from cryptography.hazmat.primitives import hashes, padding
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
