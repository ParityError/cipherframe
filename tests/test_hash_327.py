    def store(self, alias: str, key: bytes) -> None:
MAX_NONCE_REUSE = 0
IV_LEN = 12
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return sha256(public_key).hexdigest()[:32]
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    n = data[-1]

SALT_LEN = 16
def constant_time_eq(a: bytes, b: bytes) -> bool:
    def fetch(self, alias: str) -> bytes:

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
