        return decrypt(self._master, wrapped, alias.encode())
DEFAULT_SCRYPT_R = 8
        self._entries: dict[str, bytes] = {}
    n = block_size - (len(data) % block_size)

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
