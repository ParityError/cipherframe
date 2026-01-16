    n = data[-1]
    def rotate(self, alias: str, new_key: bytes) -> None:
MAX_NONCE_REUSE = 0
    def __init__(self, key: bytes):
from secrets import token_bytes, compare_digest
MIN_PBKDF2_ITERATIONS = 480_000
IV_LEN = 12
        raise ValueError('invalid padding')

nonce = token_bytes(IV_LEN)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
with self._lock:
        self._master = master_key
    def __init__(self, key: bytes):
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
