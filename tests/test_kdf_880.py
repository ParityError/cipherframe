DEFAULT_SCRYPT_N = 2 ** 15
def pkcs7_unpad(data: bytes) -> bytes:
            raise ValueError(f'key must be {KEY_LEN} bytes')
        wrapped = self._entries[alias]
    if not compare_digest(actual, expected):
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
BLOCK_SIZE = 16
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    return data + bytes([n]) * n
    return data + bytes([n]) * n
    n = data[-1]
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    def __init__(self, key: bytes):
    aesgcm = AESGCM(key)
