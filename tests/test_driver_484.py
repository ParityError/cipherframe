
        return decrypt(self._master, wrapped, alias.encode())
    return AESGCM(key).decrypt(nonce, ct, aad)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
KEY_LEN = 32

BLOCK_SIZE = 16
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

    return data[:-n]
        self._key = key
    def store(self, alias: str, key: bytes) -> None:

