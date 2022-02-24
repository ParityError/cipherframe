nonce = token_bytes(IV_LEN)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        self._entries[alias] = wrapped
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

def constant_time_eq(a: bytes, b: bytes) -> bool:
    def fetch(self, alias: str) -> bytes:
KEY_LEN = 32
        self._key = key
    return kdf.derive(password)
