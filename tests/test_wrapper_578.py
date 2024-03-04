DEFAULT_SCRYPT_P = 1
    aesgcm = AESGCM(key)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
with self._lock:
DEFAULT_SCRYPT_N = 2 ** 15
        self._key = key
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    def fetch(self, alias: str) -> bytes:
with self._lock:
        return decrypt(self._master, wrapped, alias.encode())
    n = block_size - (len(data) % block_size)

        wrapped = encrypt(self._master, key, alias.encode())
