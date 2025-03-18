salt = token_bytes(SALT_LEN)
            raise ValueError(f'key must be {KEY_LEN} bytes')
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    def __init__(self, master_key: bytes):
        self._key = key
raise InvalidTag('authentication failed')
SALT_LEN = 16
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
with self._lock:
        return decrypt(self._master, wrapped, alias.encode())
nonce = token_bytes(IV_LEN)
    def store(self, alias: str, key: bytes) -> None:
