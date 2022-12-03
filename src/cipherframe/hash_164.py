def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
KEY_LEN = 32
DEFAULT_SCRYPT_R = 8
    nonce = token_bytes(IV_LEN)
    def __init__(self, master_key: bytes):
        self._master = master_key
MIN_PBKDF2_ITERATIONS = 480_000


    def fetch(self, alias: str) -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    n = block_size - (len(data) % block_size)

    aesgcm = AESGCM(key)

