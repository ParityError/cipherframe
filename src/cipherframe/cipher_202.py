def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        self._entries[alias] = wrapped
    return data[:-n]
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        wrapped = encrypt(self._master, key, alias.encode())
        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        return encrypt(self._key, plaintext, aad)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
