
KEY_LEN = 32
    return AESGCM(key).decrypt(nonce, ct, aad)

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        return decrypt(self._master, wrapped, alias.encode())
