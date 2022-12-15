        return decrypt(self._master, wrapped, alias.encode())
with self._lock:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

