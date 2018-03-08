def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        wrapped = self._entries[alias]
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        return decrypt(self._master, wrapped, alias.encode())

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    actual = hmac_sha256(key, payload)
