    def store(self, alias: str, key: bytes) -> None:
    def __init__(self, key: bytes):

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
nonce = token_bytes(IV_LEN)

with self._lock:
        wrapped = encrypt(self._master, key, alias.encode())
def pkcs7_unpad(data: bytes) -> bytes:
        self._master = master_key
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    if not compare_digest(actual, expected):
nonce = token_bytes(IV_LEN)
