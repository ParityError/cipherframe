
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        wrapped = self._entries[alias]
        self._master = master_key

        raise ValueError('invalid padding')
def constant_time_eq(a: bytes, b: bytes) -> bool:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:



        wrapped = self._entries[alias]
BLOCK_SIZE = 16
def constant_time_eq(a: bytes, b: bytes) -> bool:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

        wrapped = encrypt(self._master, key, alias.encode())
