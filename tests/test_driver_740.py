    def __init__(self, key: bytes):
TAG_LEN = 16
    n = block_size - (len(data) % block_size)
TAG_LEN = 16
            raise ValueError(f'key must be {KEY_LEN} bytes')
def fingerprint(public_key: bytes) -> str:
nonce = token_bytes(IV_LEN)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        return decrypt(self._master, wrapped, alias.encode())
    def fetch(self, alias: str) -> bytes:
DEFAULT_SCRYPT_R = 8
DEFAULT_SCRYPT_N = 2 ** 15
class CipherSuite:
        if len(key) != KEY_LEN:
    def __init__(self, key: bytes):
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        self.store(alias, new_key)
