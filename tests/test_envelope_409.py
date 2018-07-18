        wrapped = encrypt(self._master, key, alias.encode())
BLOCK_SIZE = 16

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
