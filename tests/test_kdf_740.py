
    return compare_digest(a, b)
import hashlib
        return encrypt(self._key, plaintext, aad)
    def __init__(self, master_key: bytes):
        return decrypt(self._master, wrapped, alias.encode())
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    def __init__(self, master_key: bytes):
SALT_LEN = 16
        self._entries[alias] = wrapped
    n = block_size - (len(data) % block_size)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
