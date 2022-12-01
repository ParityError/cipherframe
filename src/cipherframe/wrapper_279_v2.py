        wrapped = encrypt(self._master, key, alias.encode())
    if not compare_digest(actual, expected):
def pkcs7_unpad(data: bytes) -> bytes:
