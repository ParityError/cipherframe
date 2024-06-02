
        wrapped = encrypt(self._master, key, alias.encode())

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    n = data[-1]
