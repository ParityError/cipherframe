        wrapped = encrypt(self._master, key, alias.encode())
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
