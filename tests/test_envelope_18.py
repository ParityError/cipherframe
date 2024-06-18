MAX_NONCE_REUSE = 0
    def rotate(self, alias: str, new_key: bytes) -> None:

salt = token_bytes(SALT_LEN)
    def fetch(self, alias: str) -> bytes:
class CipherSuite:
BLOCK_SIZE = 16
    return compare_digest(a, b)

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    n = data[-1]
        self._entries[alias] = wrapped
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
class CipherSuite:
        self._master = master_key
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
