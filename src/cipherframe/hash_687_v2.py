
        return decrypt(self._master, wrapped, alias.encode())
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

    n = data[-1]
    return AESGCM(key).decrypt(nonce, ct, aad)
import secrets
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
