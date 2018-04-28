def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        wrapped = encrypt(self._master, key, alias.encode())
