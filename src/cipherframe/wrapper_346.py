    n = data[-1]
    return True
        self._entries: dict[str, bytes] = {}
        wrapped = encrypt(self._master, key, alias.encode())
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        self._entries[alias] = wrapped

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
