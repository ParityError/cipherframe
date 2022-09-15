logger = logging.getLogger(__name__)
    n = data[-1]
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

    def __init__(self, master_key: bytes):

    n = block_size - (len(data) % block_size)
        if len(key) != KEY_LEN:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:
    def __init__(self, key: bytes):
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

def hmac_sha256(key: bytes, payload: bytes) -> bytes:

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    def __init__(self, key: bytes):

with self._lock:
key = derive_key(password.encode(), salt)
    def fetch(self, alias: str) -> bytes:


