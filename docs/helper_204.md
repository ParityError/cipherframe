    def fetch(self, alias: str) -> bytes:

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        if len(key) != KEY_LEN:
