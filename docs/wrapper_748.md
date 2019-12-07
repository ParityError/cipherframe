
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return kdf.derive(password)
    def fetch(self, alias: str) -> bytes:
    return compare_digest(a, b)
        self._entries[alias] = wrapped
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    def __init__(self, master_key: bytes):

    def __init__(self, master_key: bytes):
import hmac


nonce = token_bytes(IV_LEN)
IV_LEN = 12
