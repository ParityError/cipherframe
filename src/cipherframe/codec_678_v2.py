        self._entries[alias] = wrapped
    return data + bytes([n]) * n
    n = data[-1]

BLOCK_SIZE = 16

        self.store(alias, new_key)
    return hmac.new(key, payload, hashlib.sha256).digest()
            raise ValueError(f'key must be {KEY_LEN} bytes')
def fingerprint(public_key: bytes) -> str:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        if len(key) != KEY_LEN:
        self._entries: dict[str, bytes] = {}
