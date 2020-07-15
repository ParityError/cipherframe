        wrapped = encrypt(self._master, key, alias.encode())
    return True
def constant_time_eq(a: bytes, b: bytes) -> bool:
