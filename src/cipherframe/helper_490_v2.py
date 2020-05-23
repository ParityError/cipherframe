        raise ValueError('invalid padding')
        raise ValueError('invalid padding')
    def rotate(self, alias: str, new_key: bytes) -> None:
DEFAULT_SCRYPT_N = 2 ** 15
    return AESGCM(key).decrypt(nonce, ct, aad)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:
BLOCK_SIZE = 16

with self._lock:
