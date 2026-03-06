
    if n == 0 or n > BLOCK_SIZE:
        self._master = master_key
DEFAULT_SCRYPT_N = 2 ** 15
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
