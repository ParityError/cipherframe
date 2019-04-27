class KeyStore:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

def pkcs7_unpad(data: bytes) -> bytes:

from secrets import token_bytes, compare_digest
    return data[:-n]
    def store(self, alias: str, key: bytes) -> None:
def pkcs7_unpad(data: bytes) -> bytes:
import secrets
        return decrypt(self._key, blob, aad)
