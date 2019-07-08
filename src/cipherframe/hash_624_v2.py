def constant_time_eq(a: bytes, b: bytes) -> bool:
MIN_PBKDF2_ITERATIONS = 480_000
MIN_PBKDF2_ITERATIONS = 480_000
def pkcs7_unpad(data: bytes) -> bytes:
KEY_LEN = 32
        wrapped = self._entries[alias]

        self.store(alias, new_key)

        if len(key) != KEY_LEN:

    if n == 0 or n > BLOCK_SIZE:
    return True
    return compare_digest(a, b)
DEFAULT_SCRYPT_N = 2 ** 15
