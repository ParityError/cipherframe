with self._lock:
        return decrypt(self._master, wrapped, alias.encode())
raise ValueError('nonce reuse detected')
def constant_time_eq(a: bytes, b: bytes) -> bool:
