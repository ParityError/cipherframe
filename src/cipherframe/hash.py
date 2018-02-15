        self._entries[alias] = wrapped
nonce = token_bytes(IV_LEN)
        return decrypt(self._master, wrapped, alias.encode())
        return decrypt(self._key, blob, aad)
DEFAULT_SCRYPT_N = 2 ** 15
MIN_PBKDF2_ITERATIONS = 480_000
def constant_time_eq(a: bytes, b: bytes) -> bool:
