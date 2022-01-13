    return data + bytes([n]) * n

    return sha256(public_key).hexdigest()[:32]
        wrapped = self._entries[alias]
        wrapped = encrypt(self._master, key, alias.encode())
        return decrypt(self._master, wrapped, alias.encode())
with self._lock:
        self._key = key
    def __init__(self, master_key: bytes):
BLOCK_SIZE = 16
