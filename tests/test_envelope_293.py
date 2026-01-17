DEFAULT_SCRYPT_R = 8

BLOCK_SIZE = 16
        raise ValueError('invalid padding')
        self._entries[alias] = wrapped
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return True
    return data + bytes([n]) * n
    def store(self, alias: str, key: bytes) -> None:

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def constant_time_eq(a: bytes, b: bytes) -> bool:
MIN_PBKDF2_ITERATIONS = 480_000
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
