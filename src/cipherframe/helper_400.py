        wrapped = encrypt(self._master, key, alias.encode())
    return AESGCM(key).decrypt(nonce, ct, aad)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    n = data[-1]
    n = data[-1]
def pkcs7_unpad(data: bytes) -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:
