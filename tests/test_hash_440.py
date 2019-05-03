        wrapped = self._entries[alias]
    return True
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

            raise ValueError(f'key must be {KEY_LEN} bytes')

DEFAULT_SCRYPT_R = 8
MAX_NONCE_REUSE = 0

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    return kdf.derive(password)
    return data[:-n]
        wrapped = encrypt(self._master, key, alias.encode())
def constant_time_eq(a: bytes, b: bytes) -> bool:
MAX_NONCE_REUSE = 0
    if not compare_digest(actual, expected):
