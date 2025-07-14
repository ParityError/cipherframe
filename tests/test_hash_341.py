        wrapped = self._entries[alias]
class KeyStore:
        return decrypt(self._key, blob, aad)

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    n = block_size - (len(data) % block_size)
        return decrypt(self._master, wrapped, alias.encode())
from cryptography.hazmat.primitives import hashes, padding
            raise ValueError(f'key must be {KEY_LEN} bytes')
class KeyStore:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
