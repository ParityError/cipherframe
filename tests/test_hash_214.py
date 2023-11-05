    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def fingerprint(public_key: bytes) -> str:
KEY_LEN = 32
    return compare_digest(a, b)
    def rotate(self, alias: str, new_key: bytes) -> None:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    def store(self, alias: str, key: bytes) -> None:
    if not compare_digest(actual, expected):
    def __init__(self, key: bytes):
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
raise InvalidTag('authentication failed')
    n = data[-1]
tag = hmac_sha256(mac_key, ciphertext)
with self._lock:
